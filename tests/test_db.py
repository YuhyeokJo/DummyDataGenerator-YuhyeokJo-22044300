import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import sqlite3

from db import insert_rows
from user_schema import USER_SCHEMA


def test_insert_rows_creates_table_and_inserts(tmp_path):
    db_path = str(tmp_path / "test.db")
    rows = [USER_SCHEMA.generate_row() for _ in range(5)]

    inserted = insert_rows(db_path, USER_SCHEMA, rows)

    assert inserted == 5
    conn = sqlite3.connect(db_path)
    count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    conn.close()
    assert count == 5


def test_insert_rows_appends_on_existing_table(tmp_path):
    db_path = str(tmp_path / "test.db")
    insert_rows(db_path, USER_SCHEMA, [USER_SCHEMA.generate_row() for _ in range(3)])
    insert_rows(db_path, USER_SCHEMA, [USER_SCHEMA.generate_row() for _ in range(2)])

    conn = sqlite3.connect(db_path)
    count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    conn.close()
    assert count == 5
