#!/usr/bin/env python3
"""
L9IRCH web panel — landing page, user portal, and owner dashboard.

Local:
    python web/app.py
    python web/app.py --db data/l9irch.db

Railway:
    gunicorn app:app --bind 0.0.0.0:$PORT

Environment:
    L9IRCH_WEB_DB              path to SQLite (default: web/demo.db)
    L9IRCH_WEB_ADMIN_PASSWORD  owner dashboard password
    L9IRCH_WEB_SECRET          Flask session secret
    L9IRCH_WEB_HTTPS=1         mark session cookies Secure
"""
from __future__ import annotations

import hashlib
import hmac
import ipaddress
import os
import re
import secrets
import time
from datetime import timedelta
from functools import wraps
from pathlib import Path
from urllib.parse import urlparse

from flask import (
    Flask,
    abort,
    flash,
    g,
    jsonify,
    redirect,
    render_template,
    request,
    send_file,
    session,
    url_for,
)
from werkzeug.middleware.proxy_fix import ProxyFix

import i18n
from webdb import CERT_FILE, configure

db = configure()
DB_PATH = db.path
WEB_DIR = Path(__file__).resolve().parent
TELEGRAM_URL = "https://t.me/L9iRCH_Community"
ADMIN_PASSWORD = os.environ.get("L9IRCH_WEB_ADMIN_PASSWORD", "l9irch-admin")
DEMO_MODE = bool(getattr(db, "demo", False))
LANG_COOKIE = "l9irch_lang"

app = Flask(__name__)
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)
app.secret_key = os.environ.get("L9IRCH_WEB_SECRET") or secrets.token_hex(32)
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=os.environ.get("L9IRCH_WEB_HTTPS") == "1",
    PERMANENT_SESSION_LIFETIME=timedelta(days=7),
    MAX_CONTENT_LENGTH=64 * 1024,
)

STATUS_LABELS = {
    "unused": ("متاح", "ok"),
    "used": ("نشط", "live"),
    "banned": ("محظور", "bad"),
    "expired": ("منتهي", "muted"),
    "active": ("نشط", "live"),
}

app.jinja_env.filters["ts"] = db.fmt_ts
app.jinja_env.filters["remaining"] = db.remaining_label
app.jinja_env.filters["duration"] = db.duration_label
app.jinja_env.globals["status_label"] = lambda s: STATUS_LABELS.get(s, (s, "muted"))[0]
app.jinja_env.globals["status_class"] = lambda s: STATUS_LABELS.get(s, (s, "muted"))[1]


def reseller_token(uid: str) -> str:
    raw = f"reseller:{uid}".encode()
    return hmac.new(app.secret_key.encode(), raw, hashlib.sha256).hexdigest()[:20]


app.jinja_env.globals["reseller_login_url"] = lambda uid: url_for(
    "reseller_login", uid=str(uid), token=reseller_token(str(uid)), _external=True
)


# ─── helpers ─────────────────────────────────────────────────────────────────

def csrf_token() -> str:
    token = session.get("_csrf")
    if not token:
        token = secrets.token_urlsafe(32)
        session["_csrf"] = token
    return token


def require_csrf() -> None:
    expected = session.get("_csrf", "")
    supplied = request.form.get("_csrf", "")
    if not expected or not hmac.compare_digest(supplied, expected):
        abort(400, description="CSRF token mismatch")


def admin_required(view):
    @wraps(view)
    def wrapper(*args, **kwargs):
        if not session.get("admin"):
            return redirect(url_for("admin_login", next=request.path))
        return view(*args, **kwargs)

    return wrapper


def reseller_required(view):
    @wraps(view)
    def wrapper(*args, **kwargs):
        uid = session.get("reseller_uid", "")
        if not uid.isdigit() or not reseller_active(uid):
            session.pop("reseller_uid", None)
            return redirect(url_for("reseller_login"))
        return view(*args, **kwargs)

    return wrapper


def reseller_active(uid: str) -> bool:
    row = db.get_reseller(uid)
    if not row:
        return False
    try:
        return int(row.get("expires_at") or 0) > int(time.time())
    except (TypeError, ValueError):
        return False


def valid_ip(value: str) -> bool:
    try:
        ipaddress.ip_address(value)
        return True
    except ValueError:
        return False


def clean_key(value: str) -> str:
    return re.sub(r"\s+", "", (value or "")).strip().upper()


def safe_next(target: str | None) -> str:
    if not target:
        return url_for("admin")
    parsed = urlparse(target)
    if parsed.scheme or parsed.netloc or not target.startswith("/") or target.startswith("//"):
        return url_for("admin")
    return target


def feature_cards() -> list[dict]:
    cards = []
    for row in db.list_features():
        state = db.get_proxy_state(row["port"])
        cards.append(
            {
                "name": row["name"],
                "port": row["port"],
                "enabled": bool(row["enabled"]),
                "running": bool(state and state["running"]),
                "payload": row["payload_dir"],
            }
        )
    return cards


def t(key: str, **kwargs) -> str:
    text = i18n.translate(getattr(g, "lang", "ar"), key)
    if kwargs:
        try:
            text = text.format(**kwargs)
        except (KeyError, IndexError, ValueError):
            pass
    return text


def portal_result(code: str, ip: str | None = None) -> dict | None:
    row = db.get_key(code)
    if not row:
        return None
    status = row["status"]
    used_ip = row["used_by_ip"] or ip or ""
    expires_at = None
    ip_status = None
    if used_ip:
        ip_row = db.get_ip(used_ip)
        if ip_row:
            expires_at = int(ip_row["expires_at"] or 0)
            ip_status = db.ip_status(used_ip)
    label, css = STATUS_LABELS.get(status, (status, "muted"))
    label = t(f"status_{status}") if f"status_{status}" in i18n.MESSAGES else label
    if status == "used" and ip_status == "EXPIRED":
        label, css = t("status_expired"), "muted"
    elif status == "used" and ip_status == "BANNED":
        label, css = t("status_banned"), "bad"
    return {
        "key": row["key_code"],
        "status": status,
        "status_label": label,
        "status_class": css,
        "ip": used_ip,
        "ip_status": ip_status,
        "expires_at": expires_at,
        "duration": int(row["duration_sec"] or 0),
        "uid": row["used_by_uid"] or "",
    }


def demo_keys() -> list[str]:
    if not DEMO_MODE:
        return []
    return db.demo_keys()


def admin_data() -> dict:
    return {
        "stats": db.stats(),
        "features": feature_cards(),
        "keys": db.list_keys(80),
        "ips": db.list_ips(120),
        "resellers": db.list_resellers(),
        "visitors": db.list_visitors(12),
        "logs": db.list_logs(30),
        "durations": db.DURATION_OPTIONS,
        "prices": {int(p["duration_sec"]): int(p["price_cents"]) for p in db.list_prices()},
        "maintenance": db.maintenance_active(),
    }


# ─── public ──────────────────────────────────────────────────────────────────

@app.before_request
def pick_language():
    cookie = request.cookies.get(LANG_COOKIE)
    g.lang = i18n.normalize_lang(cookie) if cookie else "ar"
    g.lang_chosen = bool(cookie)
    g.show_lang_modal = bool(
        not cookie
        and request.endpoint in ("landing", "portal", "portal_action")
    )
    # The owner dashboard is Arabic-only; keep it consistent even if the
    # public site is set to French or Vietnamese.
    if request.path.startswith("/admin") or request.path.startswith("/reseller"):
        g.lang = "ar"
        g.show_lang_modal = False


@app.context_processor
def inject_globals():
    lang = getattr(g, "lang", "ar")
    return {
        "brand": "L9IRCH",
        "telegram_url": TELEGRAM_URL,
        "is_demo": DEMO_MODE,
        "db_name": DB_PATH.name,
        "csrf_token": csrf_token,
        "current_year": time.strftime("%Y"),
        "t": t,
        "lang": lang,
        "html_lang": i18n.HTML_LANG.get(lang, "ar"),
        "text_dir": i18n.TEXT_DIR.get(lang, "rtl"),
        "lang_names": i18n.LANG_NAMES,
        "langs": i18n.LANGS,
        "show_lang_modal": getattr(g, "show_lang_modal", False),
    }


@app.get("/")
def landing():
    stats = db.stats()
    features = feature_cards()
    online = any(f["running"] for f in features) and not db.maintenance_active()
    return render_template(
        "landing.html",
        stats=stats,
        features=features,
        online=online,
        maintenance=db.maintenance_active(),
    )


@app.post("/set-language")
def set_language():
    require_csrf()
    lang = i18n.normalize_lang(request.form.get("lang"))
    response = redirect(safe_next(request.form.get("next")))
    response.set_cookie(
        LANG_COOKIE,
        lang,
        max_age=365 * 24 * 3600,
        samesite="Lax",
        secure=os.environ.get("L9IRCH_WEB_HTTPS") == "1",
        httponly=False,
    )
    return response


@app.get("/portal")
def portal():
    return render_template(
        "portal.html",
        result=None,
        error=None,
        demo_keys=demo_keys(),
        maintenance=db.maintenance_active(),
    )


@app.post("/portal")
def portal_action():
    require_csrf()
    action = request.form.get("action", "activate")
    code = clean_key(request.form.get("key", ""))
    error = None
    result = None

    if not code:
        error = t("error_key_required")
    elif action == "status":
        result = portal_result(code)
        if not result:
            error = t("error_key_missing")
    else:
        ip = request.form.get("ip", "").strip()
        uid_raw = request.form.get("uid", "").strip()
        if not valid_ip(ip):
            error = t("error_ip_invalid")
        elif uid_raw and not uid_raw.lstrip("-").isdigit():
            error = t("error_uid_invalid")
        elif db.maintenance_active():
            error = t("error_maintenance")
        else:
            row = db.get_key(code)
            if not row:
                error = t("error_key_missing")
            elif row["status"] == "unused":
                existing = db.get_ip(ip)
                if (
                    existing
                    and existing["status"] == "active"
                    and existing["key_used"]
                    and existing["key_used"] != code
                ):
                    error = t("error_ip_used")
                else:
                    db.activate_key(code, ip, int(uid_raw) if uid_raw else 0)
                    result = portal_result(code, ip)
                    flash(t("success_activated"), "success")
            elif row["status"] == "used":
                if row["used_by_ip"] == ip:
                    result = portal_result(code, ip)
                    flash(t("info_same_ip"), "info")
                else:
                    error = t("error_key_used_other", ip=row["used_by_ip"] or "—")
            elif row["status"] == "banned":
                error = t("error_key_banned")
            else:
                error = t("error_key_expired")

    return render_template(
        "portal.html",
        result=result,
        error=error,
        demo_keys=demo_keys(),
        maintenance=db.maintenance_active(),
        submitted_key=code,
    )


@app.get("/api/my-ip")
def api_my_ip():
    forwarded = request.headers.get("X-Forwarded-For", "")
    ip = forwarded.split(",")[0].strip() if forwarded else (request.remote_addr or "")
    return jsonify({"ip": ip})


@app.get("/cert")
def download_cert():
    if not CERT_FILE.is_file():
        abort(404)
    return send_file(
        CERT_FILE,
        as_attachment=True,
        download_name="L9IRCH-mitmproxy-ca-cert.cer",
        mimetype="application/x-x509-ca-cert",
    )


# ─── admin auth ──────────────────────────────────────────────────────────────

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if session.get("admin"):
        return redirect(url_for("admin"))
    error = None
    if request.method == "POST":
        require_csrf()
        password = request.form.get("password", "")
        if hmac.compare_digest(password, ADMIN_PASSWORD):
            session.clear()
            session["admin"] = True
            session.permanent = True
            session["_csrf"] = secrets.token_urlsafe(32)
            flash("تم تسجيل الدخول.", "success")
            return redirect(safe_next(request.args.get("next")))
        time.sleep(0.35)
        error = "كلمة المرور غير صحيحة."
    return render_template("admin_login.html", error=error)


@app.post("/admin/logout")
@admin_required
def admin_logout():
    require_csrf()
    session.clear()
    flash("تم تسجيل الخروج.", "info")
    return redirect(url_for("landing"))


# ─── admin dashboard ─────────────────────────────────────────────────────────

@app.get("/admin")
@admin_required
def admin():
    data = admin_data()
    generated = session.pop("generated", [])
    return render_template("admin.html", **data, generated=generated)


@app.post("/admin/generate")
@admin_required
def admin_generate():
    require_csrf()
    try:
        seconds = int(request.form.get("duration", "2592000"))
        count = int(request.form.get("count", "1"))
    except ValueError:
        flash("قيمة غير صالحة.", "error")
        return redirect(url_for("admin"))
    if seconds <= 0 or count < 1:
        flash("المدة أو العدد غير صالح.", "error")
        return redirect(url_for("admin"))
    count = min(count, 25)
    codes = [db.create_key(seconds, "web") for _ in range(count)]
    session["generated"] = codes
    flash(f"تم إنشاء {len(codes)} مفتاح.", "success")
    return redirect(url_for("admin") + "#keys")


@app.post("/admin/key/<code>/<action>")
@admin_required
def admin_key_action(code: str, action: str):
    require_csrf()
    code = clean_key(code)
    if action == "ban":
        row = db.ban_key(code)
        flash("تم حظر المفتاح." if row else "المفتاح غير موجود.", "success" if row else "error")
    elif action == "delete":
        row = db.delete_key(code)
        flash("تم حذف المفتاح." if row else "المفتاح غير موجود.", "success" if row else "error")
    elif action == "reset":
        ok, detail = db.reset_key(code)
        flash("تمت إعادة المفتاح للاستخدام." if ok else f"تعذر: {detail}", "success" if ok else "error")
    else:
        abort(404)
    return redirect(url_for("admin") + "#keys")


@app.post("/admin/ip/<path:ip>/revoke")
@admin_required
def admin_ip_revoke(ip: str):
    require_csrf()
    if not valid_ip(ip):
        abort(400)
    ok = db.revoke_ip(ip)
    flash("تم حذف الـ IP." if ok else "الـ IP غير موجود.", "success" if ok else "error")
    return redirect(url_for("admin") + "#ips")


@app.post("/admin/reseller/add")
@admin_required
def admin_reseller_add():
    require_csrf()
    uid = request.form.get("uid", "").strip()
    username = request.form.get("username", "").strip()[:64]
    try:
        days = int(request.form.get("days", "30"))
    except ValueError:
        days = 30
    if not uid.isdigit():
        flash("معرّف البائع يجب أن يكون أرقاماً.", "error")
    elif not 1 <= days <= 365:
        flash("المدة يجب أن تكون بين 1 و365 يوم.", "error")
    else:
        db.add_reseller(int(uid), days * 86400, "web", username)
        flash(f"تمت إضافة البائع {uid} لمدة {days} يوم.", "success")
    return redirect(url_for("admin") + "#resellers")


@app.post("/admin/reseller/<uid>/remove")
@admin_required
def admin_reseller_remove(uid: str):
    require_csrf()
    ok = db.remove_reseller(uid)
    flash("تم حذف البائع." if ok else "البائع غير موجود.", "success" if ok else "error")
    return redirect(url_for("admin") + "#resellers")


@app.post("/admin/seller/create")
@admin_required
def admin_seller_create():
    require_csrf()
    uid = request.form.get("uid", "").strip()
    username = re.sub(r"[^a-zA-Z0-9_.-]", "", request.form.get("login_user", "").strip().lower())
    password = request.form.get("password", "")
    if not uid.isdigit() or len(username) < 3 or len(password) < 4:
        flash("بيانات الحساب غير صالحة.", "error")
        return redirect(url_for("admin") + "#resellers")
    try:
        dollars = float(request.form.get("balance", "0").replace(",", "."))
        days = int(request.form.get("days", "30"))
    except ValueError:
        flash("الرصيد أو المدة غير صالحين.", "error")
        return redirect(url_for("admin") + "#resellers")
    if dollars < 0 or not 1 <= days <= 365:
        flash("الرصيد أو المدة غير صالحين.", "error")
        return redirect(url_for("admin") + "#resellers")
    existing = db.get_reseller_by_login(username)
    if existing and str(existing["telegram_id"]) != uid:
        flash("اسم المستخدم مستخدم من بائع آخر.", "error")
        return redirect(url_for("admin") + "#resellers")
    db.create_reseller_account(
        int(uid), username, password, int(round(dollars * 100)), days,
        request.form.get("telegram_username", "").strip()[:64],
    )
    flash(f"تم إنشاء حساب البائع {username} برصيد {dollars:.2f}$.", "success")
    return redirect(url_for("admin") + "#resellers")


@app.post("/admin/seller/<uid>/balance")
@admin_required
def admin_seller_balance(uid: str):
    require_csrf()
    if not uid.isdigit():
        abort(400)
    try:
        dollars = float(request.form.get("balance", "-1").replace(",", "."))
    except ValueError:
        flash("رقم غير صالح.", "error")
        return redirect(url_for("admin") + "#resellers")
    if dollars < 0:
        flash("رقم غير صالح.", "error")
        return redirect(url_for("admin") + "#resellers")
    db.set_reseller_balance(int(uid), int(round(dollars * 100)))
    flash(f"تم ضبط رصيد البائع {uid} إلى {dollars:.2f}$.", "success")
    return redirect(url_for("admin") + "#resellers")


@app.post("/admin/price")
@admin_required
def admin_price():
    require_csrf()
    try:
        seconds = int(request.form.get("duration", "0"))
        dollars = float(request.form.get("price", "-1").replace(",", "."))
    except ValueError:
        flash("قيمة غير صالحة.", "error")
        return redirect(url_for("admin") + "#resellers")
    if seconds <= 0 or dollars < 0:
        flash("قيمة غير صالحة.", "error")
        return redirect(url_for("admin") + "#resellers")
    db.set_price(seconds, int(round(dollars * 100)))
    flash("تم تحديث السعر — البوت والموقع يستخدمان القيمة نفسها.", "success")
    return redirect(url_for("admin") + "#resellers")


# ─── reseller panel ──────────────────────────────────────────────────────────

@app.route("/reseller/login", methods=["GET", "POST"])
def reseller_login():
    error = None
    username = ""

    if session.get("reseller_uid") and reseller_active(session["reseller_uid"]):
        return redirect(url_for("reseller"))

    if request.method == "POST":
        require_csrf()
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        row = db.reseller_login(username, password)
        if not row:
            time.sleep(0.35)
            error = "اسم المستخدم أو كلمة المرور غير صحيحة."
        else:
            session.clear()
            session["reseller_uid"] = str(row["telegram_id"])
            session.permanent = True
            session["_csrf"] = secrets.token_urlsafe(32)
            flash("تم تسجيل دخول البائع.", "success")
            return redirect(url_for("reseller"))
    else:
        # Legacy magic link from the admin table (still works if needed).
        uid = request.args.get("uid", "").strip()
        token = request.args.get("token", "").strip()
        if uid and token and uid.isdigit():
            if hmac.compare_digest(token, reseller_token(uid)) and reseller_active(uid):
                session.clear()
                session["reseller_uid"] = uid
                session.permanent = True
                session["_csrf"] = secrets.token_urlsafe(32)
                flash("تم تسجيل دخول البائع.", "success")
                return redirect(url_for("reseller"))
            error = "رابط الدخول غير صالح."

    return render_template("reseller_login.html", error=error, username=username)


@app.post("/reseller/logout")
@reseller_required
def reseller_logout():
    require_csrf()
    session.clear()
    flash("تم تسجيل الخروج.", "info")
    return redirect(url_for("landing"))


@app.get("/reseller")
@reseller_required
def reseller():
    uid = session["reseller_uid"]
    row = db.get_reseller(uid) or {}
    generated = session.pop("reseller_generated", [])
    prices = {int(p["duration_sec"]): int(p["price_cents"]) for p in db.list_prices()}
    return render_template(
        "reseller.html",
        uid=uid,
        reseller=row,
        keys=db.list_keys(100, uid),
        stats=db.stats(),
        generated=generated,
        durations=db.DURATION_OPTIONS,
        prices=prices,
        cooldown=db.reseller_cooldown(uid),
        maintenance=db.maintenance_active(),
    )


@app.post("/reseller/generate")
@reseller_required
def reseller_generate():
    require_csrf()
    uid = session["reseller_uid"]
    try:
        seconds = int(request.form.get("duration", "2592000"))
    except ValueError:
        flash("قيمة غير صالحة.", "error")
        return redirect(url_for("reseller"))
    if seconds <= 0:
        flash("المدة غير صالحة.", "error")
        return redirect(url_for("reseller"))
    code, error = db.reseller_create_key(uid, seconds)
    if error:
        flash(f"تعذر الإنشاء: {error}", "error")
        return redirect(url_for("reseller"))
    session["reseller_generated"] = [code]
    flash("تم إنشاء مفتاح وخصم سعره من رصيدك.", "success")
    return redirect(url_for("reseller") + "#keys")


# ─── errors ──────────────────────────────────────────────────────────────────

@app.errorhandler(400)
def bad_request(exc):
    return render_template("error.html", code=400, message=getattr(exc, "description", "طلب غير صالح")), 400


@app.errorhandler(404)
def not_found(_exc):
    return render_template("error.html", code=404, message="الصفحة غير موجودة"), 404


@app.errorhandler(500)
def server_error(_exc):
    return render_template("error.html", code=500, message="حدث خطأ داخلي"), 500


def main() -> None:
    host = os.environ.get("L9IRCH_WEB_HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", os.environ.get("L9IRCH_WEB_PORT", "8080")))
    debug = os.environ.get("L9IRCH_WEB_DEBUG") == "1"
    if os.environ.get("L9IRCH_WEB_OPEN") == "1":
        import threading
        import webbrowser

        threading.Timer(
            1.2, lambda: webbrowser.open(f"http://127.0.0.1:{port}")
        ).start()
    app.run(host=host, port=port, debug=debug, use_reloader=debug)


if __name__ == "__main__":
    main()
