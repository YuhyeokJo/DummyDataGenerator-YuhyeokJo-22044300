"""SQLite 연결 및 더미 데이터 삽입 유틸리티."""

import sqlite3
from contextlib import contextmanager

from schema import Schema


@contextmanager
def connect(db_path: str):
    conn = sqlite3.connect(db_path)
    try:
        yield conn
    finally:
        conn.close()


def insert_rows(db_path: str, schema: Schema, rows: list) -> int:
    """rows(각 원소는 schema.fields 순서와 일치하는 tuple)를 db_path에 삽입하고 삽입 건수를 반환한다."""
    with connect(db_path) as conn:
        conn.execute(schema.create_table_sql())
        conn.executemany(schema.insert_sql(), rows)
        conn.commit()
        return len(rows)
