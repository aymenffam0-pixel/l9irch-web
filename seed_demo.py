#!/usr/bin/env python3
"""Create the web demo database with realistic sample data.

Only ``demo.db`` is seeded by default. Pointing this at a real database is
refused unless ``--force-real`` is supplied, because it clears the tables.
"""
from __future__ import annotations

import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from webdb import configure  # noqa: E402

backend = configure()
if not hasattr(backend, "db"):
    raise SystemExit("seed_demo requires local mode (unset L9IRCH_API_URL)")
db = backend.db
path = backend.path
if "demo" not in path.name.lower() and "--force-real" not in sys.argv:
    raise SystemExit(
        f"refusing to seed non-demo database: {path}\n"
        "use --force-real only if you are sure you want to clear it."
    )

db.init_db()
conn = db.conn()
now = int(time.time())

for table in (
    "proxy_logs",
    "proxy_state",
    "license_keys",
    "allowed_ips",
    "resellers",
    "bot_visitors",
    "features",
):
    conn.execute(f"DELETE FROM {table}")
conn.execute("DELETE FROM meta WHERE key='maintenance_started_at'")

conn.executemany(
    "INSERT INTO features(port,name,payload_dir,enabled) VALUES(?,?,?,1)",
    [
        (7777, "ASSEMBLY", "proxy/payload/ASSEMBLY"),
        (7778, "STREAM", "proxy/payload/STREAM"),
    ],
)

conn.executemany(
    "INSERT OR IGNORE INTO owners(tg_id) VALUES(?)",
    [(6676819684,), (8010380162,), (8583797917,)],
)

keys = [
    ("L9IRCH-HERE-DEMO-1D", 86400, "unused", None, None),
    ("L9IRCH-HERE-DEMO-7D", 604800, "unused", None, None),
    ("L9IRCH-HERE-DEMO-30D", 2592000, "unused", None, None),
    ("L9IRCH-HERE-DEMO-USED", 604800, "used", "203.0.113.10", "555000111"),
    ("L9IRCH-HERE-DEMO-EXP", 86400, "expired", "198.51.100.24", "555000222"),
    ("L9IRCH-HERE-DEMO-BAN", 2592000, "banned", "192.0.2.77", "555000333"),
]
for index, (code, duration, status, ip, uid) in enumerate(keys):
    used_at = (
        (datetime.now(timezone.utc) - timedelta(days=1)).strftime("%Y-%m-%d %H:%M:%S")
        if ip
        else None
    )
    conn.execute(
        "INSERT INTO license_keys"
        "(key_code,duration_sec,status,created_by,used_by_ip,used_by_uid,used_at,created_at) "
        "VALUES(?,?,?,?,?,?,?,datetime('now',?))",
        (code, duration, status, "demo", ip, uid, used_at, f"-{index + 1} days"),
    )

conn.executemany(
    "INSERT INTO allowed_ips(ip,expires_at,key_used,status,created_at) "
    "VALUES(?,?,?,?,datetime('now','-2 days'))",
    [
        ("203.0.113.10", now + 5 * 86400, "L9IRCH-HERE-DEMO-USED", "active"),
        ("198.51.100.24", now - 2 * 86400, "L9IRCH-HERE-DEMO-EXP", "expired"),
        ("192.0.2.77", 0, "L9IRCH-HERE-DEMO-BAN", "banned"),
    ],
)

conn.executemany(
    "INSERT INTO resellers(telegram_id,username,added_by,expires_at,created_at) "
    "VALUES(?,?,?,?,datetime('now','-10 days'))",
    [
        ("7060448894", "demo_reseller", "web", now + 20 * 86400),
        ("555000111", "demo_user", "web", now + 5 * 86400),
        ("555000999", "expired_seller", "web", now - 86400),
    ],
)

conn.executemany(
    "INSERT INTO bot_visitors(telegram_id,username,first_name,first_seen,last_seen) "
    "VALUES(?,?,?,datetime('now',?),datetime('now',?))",
    [
        ("555000111", "demo_user", "Demo", "-9 days", "-2 hours"),
        ("555000222", "expired_user", "Expired", "-8 days", "-3 days"),
        ("555000333", "banned_user", "Banned", "-7 days", "-4 days"),
        ("7060448894", "demo_reseller", "Reseller", "-20 days", "-30 minutes"),
        ("555000444", "new_visitor", "New", "-1 days", "-10 minutes"),
    ],
)

conn.executemany(
    "INSERT INTO proxy_state(port,running,pid,started_at) VALUES(?,?,?,datetime('now',?))",
    [
        (7777, 1, 4242, "-3 hours"),
        (7778, 0, None, None),
    ],
)

logs = [
    ("203.0.113.10", "GET /codepatch/assembly-csharp-patch", "SERVED_ASSEMBLY", "ASSEMBLY", 200, "-2 minutes"),
    ("203.0.113.10", "GET /abhotupdates/ios/fileinfo", "FILEINFO_PATCHED", "ASSEMBLY", 200, "-2 minutes"),
    ("198.51.100.24", "GET /codepatch/assembly-csharp-patch", "IP_BLOCKED", "ASSEMBLY", 403, "-18 minutes"),
    ("192.0.2.77", "GET /codepatch/assembly-csharp-patch", "IP_BLOCKED", "ASSEMBLY", 403, "-40 minutes"),
    ("203.0.113.10", "GET /codepatch/assembly-csharp-patch", "SERVED_ASSEMBLY", "ASSEMBLY", 206, "-1 hours"),
    ("555.0.0.1", "GET /abhotupdates/ios/fileinfo", "FILEINFO_UNTOUCHED", "ASSEMBLY", 200, "-2 hours"),
]
conn.executemany(
    "INSERT INTO proxy_logs(timestamp,client_ip,url,action,feature,status_code) "
    "VALUES(datetime('now',?),?,?,?,?,?)",
    [(ts, ip, url, action, feature, code) for ip, url, action, feature, code, ts in logs],
)

conn.commit()

print(f"Demo database ready: {path}")
print("Unused keys for testing:")
for code, _, status, _, _ in keys:
    if status == "unused":
        print(f"  {code}")
print("Admin password: l9irch-admin (change L9IRCH_WEB_ADMIN_PASSWORD)")
