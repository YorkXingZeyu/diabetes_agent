"""
db.py — SQLite 数据库层
数据存储于 ~/.diabetes_agent/data.db
"""

import sqlite3
import os
from pathlib import Path
from datetime import datetime

DB_DIR = Path.home() / ".diabetes_agent"
DB_PATH = DB_DIR / "data.db"


def get_connection() -> sqlite3.Connection:
    DB_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def _migrate_glucose_if_needed(conn: sqlite3.Connection) -> None:
    """将旧版血糖表（含 post_meal_2h / CHECK 约束）迁移到新版。"""
    row = conn.execute(
        "SELECT sql FROM sqlite_master WHERE type='table' AND name='glucose'"
    ).fetchone()
    if row is None:
        return  # 表不存在，init_db 会新建

    ddl = row[0] or ""
    if "post_meal_2h" in ddl:
        # 旧版：有 CHECK 约束 + 不含 meal_offset_min → 全量迁移
        conn.executescript("""
            ALTER TABLE glucose RENAME TO _glucose_bak;
            CREATE TABLE glucose (
                id              INTEGER PRIMARY KEY AUTOINCREMENT,
                ts              TEXT    NOT NULL DEFAULT (datetime('now', 'localtime')),
                value           REAL    NOT NULL,
                type            TEXT    NOT NULL,
                meal_offset_min INTEGER DEFAULT NULL,
                notes           TEXT    DEFAULT ''
            );
            INSERT INTO glucose (id, ts, value, type, meal_offset_min, notes)
            SELECT id, ts, value,
                CASE type WHEN 'post_meal_2h' THEN 'post_meal' ELSE type END,
                CASE type WHEN 'post_meal_2h' THEN 120       ELSE NULL  END,
                notes
            FROM _glucose_bak;
            DROP TABLE _glucose_bak;
        """)
    elif "meal_offset_min" not in ddl:
        # 中间态：表存在但缺少新列
        conn.execute(
            "ALTER TABLE glucose ADD COLUMN meal_offset_min INTEGER DEFAULT NULL"
        )


def init_db():
    """初始化数据库表结构"""
    with get_connection() as conn:
        _migrate_glucose_if_needed(conn)
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS glucose (
                id              INTEGER PRIMARY KEY AUTOINCREMENT,
                ts              TEXT    NOT NULL DEFAULT (datetime('now', 'localtime')),
                value           REAL    NOT NULL,
                type            TEXT    NOT NULL,
                meal_offset_min INTEGER DEFAULT NULL,
                notes           TEXT    DEFAULT ''
            );

            CREATE TABLE IF NOT EXISTS meals (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                ts        TEXT    NOT NULL DEFAULT (datetime('now', 'localtime')),
                food      TEXT    NOT NULL,
                carbs_g   REAL    DEFAULT 0,
                meal_type TEXT    NOT NULL CHECK(meal_type IN ('breakfast','lunch','dinner','snack')),
                gi        TEXT    DEFAULT 'medium' CHECK(gi IN ('low','medium','high')),
                notes     TEXT    DEFAULT ''
            );

            CREATE TABLE IF NOT EXISTS meds (
                id    INTEGER PRIMARY KEY AUTOINCREMENT,
                ts    TEXT    NOT NULL DEFAULT (datetime('now', 'localtime')),
                name  TEXT    NOT NULL,
                dose  TEXT    DEFAULT '',
                taken INTEGER DEFAULT 1 CHECK(taken IN (0,1)),
                notes TEXT    DEFAULT ''
            );

            CREATE TABLE IF NOT EXISTS exercises (
                id           INTEGER PRIMARY KEY AUTOINCREMENT,
                ts           TEXT    NOT NULL DEFAULT (datetime('now', 'localtime')),
                type         TEXT    NOT NULL,
                duration_min INTEGER DEFAULT 0,
                intensity    TEXT    DEFAULT 'moderate' CHECK(intensity IN ('low','moderate','high')),
                notes        TEXT    DEFAULT ''
            );

            CREATE TABLE IF NOT EXISTS reminders (
                id           INTEGER PRIMARY KEY AUTOINCREMENT,
                name         TEXT    NOT NULL,
                remind_type  TEXT    NOT NULL DEFAULT 'medication',
                hour         INTEGER NOT NULL DEFAULT 8,
                minute       INTEGER NOT NULL DEFAULT 0,
                days_of_week TEXT    NOT NULL DEFAULT '1,2,3,4,5,6,7',
                message      TEXT    DEFAULT '',
                enabled      INTEGER NOT NULL DEFAULT 1 CHECK(enabled IN (0,1)),
                created_at   TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
            );

            CREATE TABLE IF NOT EXISTS visits (
                id           INTEGER PRIMARY KEY AUTOINCREMENT,
                ts           TEXT    NOT NULL,
                hospital     TEXT    NOT NULL,
                department   TEXT    DEFAULT '',
                doctor       TEXT    DEFAULT '',
                diagnosis    TEXT    DEFAULT '',
                prescription TEXT    DEFAULT '',
                notes        TEXT    DEFAULT ''
            );
        """)


# ── Glucose ──────────────────────────────────────────────────────────────────

def insert_glucose(value: float, gtype: str, notes: str = "",
                   meal_offset_min: int = None, ts: str = None) -> int:
    with get_connection() as conn:
        if ts:
            cur = conn.execute(
                "INSERT INTO glucose (ts, value, type, meal_offset_min, notes) VALUES (?, ?, ?, ?, ?)",
                (ts, value, gtype, meal_offset_min, notes)
            )
        else:
            cur = conn.execute(
                "INSERT INTO glucose (value, type, meal_offset_min, notes) VALUES (?, ?, ?, ?)",
                (value, gtype, meal_offset_min, notes)
            )
        return cur.lastrowid


def get_glucose(hours: int = 168) -> list[dict]:
    """获取最近 hours 小时的血糖记录（默认7天）"""
    with get_connection() as conn:
        rows = conn.execute(
            """SELECT * FROM glucose
               WHERE ts >= datetime('now', 'localtime', ? || ' hours')
               ORDER BY ts""",
            (f"-{hours}",)
        ).fetchall()
    return [dict(r) for r in rows]


def get_glucose_last_n(n: int = 10) -> list[dict]:
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM glucose ORDER BY ts DESC LIMIT ?", (n,)
        ).fetchall()
    return [dict(r) for r in reversed(rows)]


# ── Meals ─────────────────────────────────────────────────────────────────────

def insert_meal(food: str, carbs_g: float, meal_type: str,
                gi: str = "medium", notes: str = "", ts: str = None) -> int:
    with get_connection() as conn:
        if ts:
            cur = conn.execute(
                "INSERT INTO meals (ts, food, carbs_g, meal_type, gi, notes) VALUES (?, ?, ?, ?, ?, ?)",
                (ts, food, carbs_g, meal_type, gi, notes)
            )
        else:
            cur = conn.execute(
                "INSERT INTO meals (food, carbs_g, meal_type, gi, notes) VALUES (?, ?, ?, ?, ?)",
                (food, carbs_g, meal_type, gi, notes)
            )
        return cur.lastrowid


def get_meals(hours: int = 168) -> list[dict]:
    with get_connection() as conn:
        rows = conn.execute(
            """SELECT * FROM meals
               WHERE ts >= datetime('now', 'localtime', ? || ' hours')
               ORDER BY ts""",
            (f"-{hours}",)
        ).fetchall()
    return [dict(r) for r in rows]


def get_meals_last_n(n: int = 10) -> list[dict]:
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM meals ORDER BY ts DESC LIMIT ?", (n,)
        ).fetchall()
    return [dict(r) for r in reversed(rows)]


# ── Medications ───────────────────────────────────────────────────────────────

def insert_med(name: str, dose: str = "", taken: int = 1, notes: str = "",
               ts: str = None) -> int:
    with get_connection() as conn:
        if ts:
            cur = conn.execute(
                "INSERT INTO meds (ts, name, dose, taken, notes) VALUES (?, ?, ?, ?, ?)",
                (ts, name, dose, taken, notes)
            )
        else:
            cur = conn.execute(
                "INSERT INTO meds (name, dose, taken, notes) VALUES (?, ?, ?, ?)",
                (name, dose, taken, notes)
            )
        return cur.lastrowid


def get_meds(hours: int = 168) -> list[dict]:
    with get_connection() as conn:
        rows = conn.execute(
            """SELECT * FROM meds
               WHERE ts >= datetime('now', 'localtime', ? || ' hours')
               ORDER BY ts""",
            (f"-{hours}",)
        ).fetchall()
    return [dict(r) for r in rows]


def get_meds_last_n(n: int = 10) -> list[dict]:
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM meds ORDER BY ts DESC LIMIT ?", (n,)
        ).fetchall()
    return [dict(r) for r in reversed(rows)]


# ── Exercises ─────────────────────────────────────────────────────────────────

def insert_exercise(etype: str, duration_min: int,
                    intensity: str = "moderate", notes: str = "",
                    ts: str = None) -> int:
    with get_connection() as conn:
        if ts:
            cur = conn.execute(
                "INSERT INTO exercises (ts, type, duration_min, intensity, notes) VALUES (?, ?, ?, ?, ?)",
                (ts, etype, duration_min, intensity, notes)
            )
        else:
            cur = conn.execute(
                "INSERT INTO exercises (type, duration_min, intensity, notes) VALUES (?, ?, ?, ?)",
                (etype, duration_min, intensity, notes)
            )
        return cur.lastrowid


def get_exercises(hours: int = 168) -> list[dict]:
    with get_connection() as conn:
        rows = conn.execute(
            """SELECT * FROM exercises
               WHERE ts >= datetime('now', 'localtime', ? || ' hours')
               ORDER BY ts""",
            (f"-{hours}",)
        ).fetchall()
    return [dict(r) for r in rows]


def get_exercises_last_n(n: int = 10) -> list[dict]:
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM exercises ORDER BY ts DESC LIMIT ?", (n,)
        ).fetchall()
    return [dict(r) for r in reversed(rows)]


# ── Reminders ─────────────────────────────────────────────────────────────────

def insert_reminder(name: str, remind_type: str = "medication",
                    hour: int = 8, minute: int = 0,
                    days_of_week: str = "1,2,3,4,5,6,7",
                    message: str = "", enabled: int = 1) -> int:
    with get_connection() as conn:
        cur = conn.execute(
            """INSERT INTO reminders (name, remind_type, hour, minute, days_of_week, message, enabled)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (name, remind_type, hour, minute, days_of_week, message, enabled)
        )
        return cur.lastrowid


def get_reminders() -> list[dict]:
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM reminders ORDER BY hour, minute"
        ).fetchall()
    return [dict(r) for r in rows]


def update_reminder(rid: int, **kwargs) -> None:
    if not kwargs:
        return
    sets = ", ".join(f"{k} = ?" for k in kwargs)
    vals = list(kwargs.values()) + [rid]
    with get_connection() as conn:
        conn.execute(f"UPDATE reminders SET {sets} WHERE id = ?", vals)


def delete_reminder(rid: int) -> None:
    with get_connection() as conn:
        conn.execute("DELETE FROM reminders WHERE id = ?", (rid,))


# ── Visits ────────────────────────────────────────────────────────────────────

def insert_visit(ts: str, hospital: str, department: str = "",
                 doctor: str = "", diagnosis: str = "",
                 prescription: str = "", notes: str = "") -> int:
    with get_connection() as conn:
        cur = conn.execute(
            """INSERT INTO visits
               (ts, hospital, department, doctor, diagnosis, prescription, notes)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (ts, hospital, department, doctor, diagnosis, prescription, notes)
        )
        return cur.lastrowid


def get_visits(n: int = 20) -> list[dict]:
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM visits ORDER BY ts DESC LIMIT ?", (n,)
        ).fetchall()
    return [dict(r) for r in rows]


def delete_visit(vid: int) -> None:
    with get_connection() as conn:
        conn.execute("DELETE FROM visits WHERE id = ?", (vid,))


# ── 数据管理 ───────────────────────────────────────────────────────────────────

VALID_TABLES = {"glucose", "meals", "meds", "exercises", "visits", "reminders"}


def clear_table(table: str) -> int:
    """清空指定表，返回删除的行数。"""
    if table not in VALID_TABLES:
        raise ValueError(f"Unknown table: {table}")
    with get_connection() as conn:
        cur = conn.execute(f"DELETE FROM {table}")
        return cur.rowcount


def get_all_records(table: str) -> list[dict]:
    """获取指定表的全部记录（按 id 升序）。"""
    if table not in VALID_TABLES:
        raise ValueError(f"Unknown table: {table}")
    with get_connection() as conn:
        rows = conn.execute(f"SELECT * FROM {table} ORDER BY id").fetchall()
    return [dict(r) for r in rows]


def replace_table_records(table: str, records: list[dict]) -> None:
    """
    用 records 完整替换指定表的数据（先清空，再按列名批量插入）。
    records 中的 id 列不插入（让数据库自增）。
    忽略 None / NaN / numpy 类型的特殊值。
    """
    import math

    if table not in VALID_TABLES:
        raise ValueError(f"Unknown table: {table}")
    if not records:
        clear_table(table)
        return

    # 过滤掉 id 列，规范化值类型
    def _clean(v):
        try:
            if v is None:
                return None
            # numpy / pandas NaN
            if isinstance(v, float) and math.isnan(v):
                return None
            # numpy int/float
            import numpy as np
            if isinstance(v, (np.integer,)):
                return int(v)
            if isinstance(v, (np.floating,)):
                return None if math.isnan(float(v)) else float(v)
        except Exception:
            pass
        return v

    cols = [c for c in records[0].keys() if c != "id"]
    placeholders = ", ".join("?" * len(cols))
    sql = f"INSERT INTO {table} ({', '.join(cols)}) VALUES ({placeholders})"

    with get_connection() as conn:
        conn.execute(f"DELETE FROM {table}")
        for row in records:
            vals = [_clean(row.get(c)) for c in cols]
            conn.execute(sql, vals)
