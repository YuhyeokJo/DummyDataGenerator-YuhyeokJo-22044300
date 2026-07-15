"""JSON 더미 데이터를 생성하여 SQLite DB에 적재하는 CLI 진입점."""

import argparse
import json

from db import insert_rows
from user_schema import USER_SCHEMA


def generate_records(schema, count: int) -> list:
    """schema 규칙으로 더미 레코드 count건을 dict 리스트로 생성한다."""
    field_names = [f.name for f in schema.fields]
    return [dict(zip(field_names, schema.generate_row())) for _ in range(count)]


def main():
    parser = argparse.ArgumentParser(description="JSON 더미 데이터를 생성해 DB에 적재한다.")
    parser.add_argument("--count", type=int, default=10, help="생성할 데이터 건수")
    parser.add_argument("--db", type=str, default="dummy.db", help="SQLite DB 파일 경로")
    parser.add_argument("--json-out", type=str, default=None, help="생성된 JSON을 저장할 파일 경로")
    args = parser.parse_args()

    records = generate_records(USER_SCHEMA, args.count)

    field_names = [f.name for f in USER_SCHEMA.fields]
    rows = [tuple(record[name] for name in field_names) for record in records]
    inserted = insert_rows(args.db, USER_SCHEMA, rows)
    print(f"{inserted}건의 더미 데이터를 {args.db}에 적재했습니다.")

    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump(records, f, ensure_ascii=False, indent=2)
        print(f"생성된 JSON을 {args.json_out}에 저장했습니다.")


if __name__ == "__main__":
    main()
