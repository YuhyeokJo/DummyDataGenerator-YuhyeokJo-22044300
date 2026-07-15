import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from main import generate_records
from user_schema import USER_SCHEMA


def test_generate_records_returns_expected_count_and_fields():
    records = generate_records(USER_SCHEMA, 4)

    assert len(records) == 4
    expected_fields = {f.name for f in USER_SCHEMA.fields}
    for record in records:
        assert set(record.keys()) == expected_fields
