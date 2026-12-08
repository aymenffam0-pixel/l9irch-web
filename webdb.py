"""Data backends for the L9IRCH web panel.

Two modes:

* local — the site and the bot share ``v6/data/l9irch.db`` (or a demo copy).
* api   — Railway (or any host) talks to ``vps_api.py`` on the VPS with an
          API key. No database is uploaded to Railway.

The Flask app only calls the small method set below, so both modes behave the
same from the templates' point of view.
"""
from __future__ import annotations

import os
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

WEB_DIR = Path(__file__).resolve().parent
PACK_ROOT = WEB_DIR.parent
BOT_ROOT = PACK_ROOT / "v6"
if not (BOT_ROOT / "config.py").is_file():
    BOT_ROOT = PACK_ROOT
if str(BOT_ROOT) not in sys.path:
    sys.path.insert(0, str(BOT_ROOT))

DEFAULT_DB = WEB_DIR / "demo.db"
CERT_FILE = WEB_DIR / "certs" / "mitmproxy-ca-cert.cer"

DURATION_OPTIONS: list[tuple[str, int]] = [
    ("⏱ 1 Day", 86400),
    ("📅 3 Days", 259200),
    ("🗓 7 Days", 604800),
    ("🗓 14 Days", 1209600),
    ("🗓 30 Days", 2592000),
    ("🗓 60 Days", 5184000),
    ("🗓 90 Days", 7776000),
]


def fmt_ts(ts: int | None) -> str:
    if not ts:
        return "—"
    return datetime.fromtimestamp(int(ts), tz=timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def duration_label(seconds: int) -> str:
    for label, secs in DURATION_OPTIONS:
        if secs == int(seconds or 0):
            return label.split(" ", 1)[1]
    days = int(seconds or 0) // 86400
    if days:
        return f"{days} Days"
    hours = int(seconds or 0) // 3600
    return f"{hours}h" if hours else f"{seconds}s"


def remaining_label(ts: int | None) -> str:
    if not ts:
        return "—"
    left = int(ts) - int(datetime.now(timezone.utc).timestamp())
    if left <= 0:
        return "expired"
    days, rem = divmod(left, 86400)
    hours, rem = divmod(rem, 3600)
    minutes = rem // 60
    if days:
        return f"{days}d {hours}h"
    if hours:
        return f"{hours}h {minutes}m"
    return f"{minutes}m"


def _db_arg() -> str | None:
    for index, arg in enumerate(sys.argv):
        if arg == "--db" and index + 1 < len(sys.argv):
            return sys.argv[index + 1]
        if arg.startswith("--db="):
            return arg.split("=", 1)[1]
    return None


class LocalBackend:
    source = "local"

    def __init__(self, path: str | Path, demo: bool | None = None):
        chosen = Path(path).expanduser().resolve()
        os.environ["L9IRCH_DB_PATH"] = str(chosen)
        self.demo = ("demo" in chosen.name.lower()) if demo is None else bool(demo)
        if self.demo:
            os.environ["L9IRCH_DATA_DIR"] = str(WEB_DIR / "data")
            os.environ["L9IRCH_LOG_DIR"] = str(WEB_DIR / "data" / "logs")

        import config as cfg  # noqa: E402
        from data import db  # noqa: E402

        db.init_db()
        self.cfg = cfg
        self.db = db
        self.path = chosen
        self.cert_file = CERT_FILE
        self.DURATION_OPTIONS = DURATION_OPTIONS

    # formatting
    def fmt_ts(self, ts):
        return self.db.fmt_ts(ts)

    def duration_label(self, seconds):
        return self.db.duration_label(seconds)

    def remaining_label(self, ts):
        return self.db.remaining_label(ts)

    # reads
    def stats(self):
        return self.db.stats()

    def list_features(self):
        return [dict(row) for row in self.db.list_features()]

    def get_proxy_state(self, port):
        row = self.db.get_proxy_state(port)
        return dict(row) if row else None

    def list_keys(self, limit=80, created_by=None):
        return [dict(row) for row in self.db.list_keys(limit, created_by)]

    def list_ips(self, limit=120):
        rows = self.db.conn().execute(
            "SELECT * FROM allowed_ips ORDER BY expires_at DESC LIMIT ?", (limit,)
        ).fetchall()
        return [dict(row) for row in rows]

    def list_resellers(self):
        return [dict(row) for row in self.db.list_resellers()]

    def get_reseller(self, uid):
        row = self.db.get_reseller(int(uid))
        return dict(row) if row else None

    def get_reseller_by_login(self, username):
        row = self.db.get_reseller_by_login(username)
        return dict(row) if row else None

    def reseller_login(self, username, password):
        row = self.db.reseller_login(username, password)
        data = dict(row) if row else None
        if data:
            data.pop("pass_hash", None)
        return data

    def reseller_create_key(self, uid, seconds):
        return self.db.create_reseller_key(int(uid), int(seconds))

    def reseller_cooldown(self, uid):
        return self.db.cooldown_left(int(uid))

    def list_prices(self):
        return [
            {"duration_sec": int(r["duration_sec"]), "price_cents": int(r["price_cents"])}
            for r in self.db.list_prices()
        ]

    def set_price(self, seconds, cents):
        return self.db.set_price(int(seconds), int(cents))

    def create_reseller_account(self, uid, username, password, balance_cents, days, telegram_username=""):
        return self.db.create_reseller_account(
            int(uid), username, password, int(balance_cents), int(days) * 86400,
            0, telegram_username,
        )

    def set_reseller_balance(self, uid, cents):
        return self.db.set_reseller_balance(int(uid), int(cents))

    def list_visitors(self, limit=12):
        return [dict(row) for row in self.db.list_visitors(limit)]

    def list_logs(self, limit=30):
        return [dict(row) for row in self.db.list_logs(limit)]

    def maintenance_active(self):
        return self.db.maintenance_active()

    def get_key(self, code):
        row = self.db.get_key(code)
        return dict(row) if row else None

    def get_ip(self, ip):
        row = self.db.get_ip(ip)
        return dict(row) if row else None

    def ip_status(self, ip):
        return self.db.ip_status(ip)

    def demo_keys(self):
        if not self.demo:
            return []
        rows = self.db.conn().execute(
            "SELECT key_code FROM license_keys WHERE created_by='demo' AND status='unused' "
            "ORDER BY created_at LIMIT 4"
        ).fetchall()
        return [row["key_code"] for row in rows]

    # writes
    def activate_key(self, code, ip, uid):
        return self.db.activate_key(code, ip, uid)

    def create_key(self, seconds, created_by="web"):
        return self.db.create_key(seconds, created_by)

    def ban_key(self, code):
        return bool(self.db.ban_key(code))

    def delete_key(self, code):
        return bool(self.db.delete_key(code))

    def reset_key(self, code):
        return self.db.reset_key(code)

    def revoke_ip(self, ip):
        return bool(self.db.revoke_ip(ip))

    def add_reseller(self, uid, days, username=""):
        return self.db.add_reseller(uid, int(days) * 86400, "web", username)

    def remove_reseller(self, uid):
        return bool(self.db.remove_reseller(uid))


class RemoteBackend:
    """HTTP client for vps_api.py. The API key never reaches the browser."""

    source = "api"

    def __init__(self, base_url: str, api_key: str):
        import requests

        self.base = base_url.rstrip("/")
        self.key = api_key
        self.session = requests.Session()
        self.demo = False
        self.path = Path("VPS API")
        self.cert_file = CERT_FILE
        self.DURATION_OPTIONS = DURATION_OPTIONS
        # Optional: read the live tunnel URL from a public GitHub file so a
        # VPS restart never needs a manual Railway variable edit.
        self.url_repo = os.environ.get("L9IRCH_URL_REPO", "").strip()
        self.url_file = os.environ.get("L9IRCH_URL_FILE", "api-url.txt").strip()
        self._dynamic_base = ""
        self._dynamic_at = 0.0

    def _resolve_base(self) -> str:
        if not self.url_repo:
            return self.base
        import time

        now = time.time()
        if self._dynamic_base and now - self._dynamic_at < 45:
            return self._dynamic_base
        url = (
            f"https://raw.githubusercontent.com/{self.url_repo}/main/"
            f"{self.url_file}?t={int(now)}"
        )
        try:
            response = self.session.get(url, timeout=8)
            if response.ok:
                value = response.text.strip()
                if value.startswith("https://") and "trycloudflare.com" in value:
                    self._dynamic_base = value.rstrip("/")
                    self._dynamic_at = now
                    return self._dynamic_base
        except Exception:
            pass
        return self._dynamic_base or self.base

    # formatting is local and pure
    def fmt_ts(self, ts):
        return fmt_ts(ts)

    def duration_label(self, seconds):
        return duration_label(seconds)

    def remaining_label(self, ts):
        return remaining_label(ts)

    def _request(self, method, path, *, json=None, params=None, allow_404=False):
        headers = {"X-API-Key": self.key, "Accept": "application/json"}
        response = self.session.request(
            method,
            self._resolve_base() + path,
            headers=headers,
            json=json,
            params=params,
            timeout=20,
        )
        if response.status_code == 404 and allow_404:
            return None
        try:
            payload = response.json()
        except ValueError:
            raise RuntimeError(f"API returned non-JSON ({response.status_code})")
        if response.status_code == 401:
            raise RuntimeError("API key rejected")
        if not response.ok or not payload.get("ok"):
            raise RuntimeError(payload.get("error") or f"API error {response.status_code}")
        return payload.get("data")

    # reads
    def stats(self):
        return self._request("GET", "/api/stats")

    def list_features(self):
        return self._request("GET", "/api/features")

    def get_proxy_state(self, port):
        return self._request("GET", f"/api/proxy-state/{int(port)}", allow_404=True)

    def list_keys(self, limit=80, created_by=None):
        params = {"limit": limit}
        if created_by:
            params["created_by"] = str(created_by)
        return self._request("GET", "/api/keys", params=params)

    def list_ips(self, limit=120):
        return self._request("GET", "/api/ips", params={"limit": limit})

    def list_resellers(self):
        return self._request("GET", "/api/resellers")

    def get_reseller(self, uid):
        return self._request("GET", f"/api/resellers/{uid}", allow_404=True)

    def get_reseller_by_login(self, username):
        try:
            return self._request(
                "POST", "/api/reseller/login-check", json={"username": username}
            )
        except RuntimeError:
            return None

    def reseller_login(self, username, password):
        try:
            return self._request(
                "POST", "/api/reseller/login",
                json={"username": username, "password": password},
            )
        except RuntimeError:
            return None

    def reseller_create_key(self, uid, seconds):
        try:
            data = self._request(
                "POST", "/api/reseller/create-key",
                json={"uid": str(uid), "duration": int(seconds)},
            )
            return data.get("code", ""), ""
        except RuntimeError as exc:
            return "", str(exc)

    def reseller_cooldown(self, uid):
        data = self._request("GET", f"/api/reseller/cooldown/{uid}")
        return int((data or {}).get("seconds", 0))

    def list_prices(self):
        return self._request("GET", "/api/prices") or []

    def set_price(self, seconds, cents):
        return self._request(
            "POST", "/api/prices",
            json={"duration": int(seconds), "price_cents": int(cents)},
        )

    def create_reseller_account(self, uid, username, password, balance_cents, days, telegram_username=""):
        return self._request(
            "POST", "/api/admin/reseller/create",
            json={
                "uid": str(uid), "username": username, "password": password,
                "balance_cents": int(balance_cents), "days": int(days),
                "telegram_username": telegram_username,
            },
        )

    def set_reseller_balance(self, uid, cents):
        return self._request(
            "POST", f"/api/admin/reseller/{uid}/balance",
            json={"balance_cents": int(cents)},
        )

    def list_visitors(self, limit=12):
        return self._request("GET", "/api/visitors", params={"limit": limit})

    def list_logs(self, limit=30):
        return self._request("GET", "/api/logs", params={"limit": limit})

    def maintenance_active(self):
        return bool(self._request("GET", "/api/maintenance"))

    def get_key(self, code):
        return self._request("GET", f"/api/keys/{code}", allow_404=True)

    def get_ip(self, ip):
        return self._request("GET", f"/api/ips/{ip}", allow_404=True)

    def ip_status(self, ip):
        return self._request("GET", f"/api/ip-status/{ip}")

    def demo_keys(self):
        return []

    # writes
    def activate_key(self, code, ip, uid):
        return self._request("POST", "/api/activate", json={"code": code, "ip": ip, "uid": uid})

    def create_key(self, seconds, created_by="web"):
        codes = self._request(
            "POST",
            "/api/keys/generate",
            json={"duration": int(seconds), "count": 1, "created_by": str(created_by)},
        )
        return codes[0] if codes else ""

    def ban_key(self, code):
        return bool(self._request("POST", f"/api/keys/{code}/ban"))

    def delete_key(self, code):
        return bool(self._request("POST", f"/api/keys/{code}/delete"))

    def reset_key(self, code):
        data = self._request("POST", f"/api/keys/{code}/reset")
        return bool(data.get("ok")), str(data.get("detail", ""))

    def revoke_ip(self, ip):
        return bool(self._request("POST", f"/api/ips/{ip}/revoke"))

    def add_reseller(self, uid, days, username=""):
        return self._request(
            "POST", "/api/resellers/add", json={"uid": str(uid), "days": int(days), "username": username}
        )

    def remove_reseller(self, uid):
        return bool(self._request("POST", f"/api/resellers/{uid}/remove"))


def configure(path: str | Path | None = None):
    api_url = os.environ.get("L9IRCH_API_URL", "").strip()
    api_key = os.environ.get("L9IRCH_API_KEY", "").strip()
    if api_url and api_key:
        return RemoteBackend(api_url, api_key)

    chosen = Path(
        path or os.environ.get("L9IRCH_WEB_DB") or _db_arg() or DEFAULT_DB
    ).expanduser()
    return LocalBackend(chosen)
