"""더미 데이터 생성 대상 스키마 정의."""

from dataclasses import dataclass, field
from typing import Any, Callable, List


@dataclass
class Field:
    name: str
    sql_type: str
    generator: Callable[[], Any]


@dataclass
class Schema:
    table_name: str
    fields: List[Field] = field(default_factory=list)

    def create_table_sql(self) -> str:
        columns = ["id INTEGER PRIMARY KEY AUTOINCREMENT"]
        columns += [f"{f.name} {f.sql_type}" for f in self.fields]
        return f"CREATE TABLE IF NOT EXISTS {self.table_name} ({', '.join(columns)})"

    def insert_sql(self) -> str:
        columns = ", ".join(f.name for f in self.fields)
        placeholders = ", ".join("?" for _ in self.fields)
        return f"INSERT INTO {self.table_name} ({columns}) VALUES ({placeholders})"

    def generate_row(self) -> tuple:
        return tuple(f.generator() for f in self.fields)
