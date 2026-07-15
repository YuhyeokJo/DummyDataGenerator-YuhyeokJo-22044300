"""예시 User 스키마와 더미 값 생성기."""

from datetime import datetime, timedelta
import random

from faker import Faker

from schema import Field, Schema

fake = Faker()


def random_created_at() -> str:
    delta_days = random.randint(0, 365 * 3)
    dt = datetime.now() - timedelta(days=delta_days)
    return dt.strftime("%Y-%m-%d %H:%M:%S")


USER_SCHEMA = Schema(
    table_name="users",
    fields=[
        Field("name", "TEXT NOT NULL", fake.name),
        Field("email", "TEXT NOT NULL", fake.unique.email),
        Field("age", "INTEGER", lambda: random.randint(18, 80)),
        Field("address", "TEXT", fake.address),
        Field("created_at", "TEXT NOT NULL", random_created_at),
    ],
)
