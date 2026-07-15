# DummyDataGenerator

테스트를 위한 JSON 더미 데이터를 생성하고, 생성된 데이터를 연결된 DB(SQLite)에 적재하는 PoC입니다.

## 개요

- 스키마에 정의된 규칙에 따라 더미 레코드를 생성합니다.
- 생성된 데이터는 SQLite DB에 삽입되며, 옵션으로 JSON 파일로도 저장할 수 있습니다.
- 기본 예시 스키마는 `users` 테이블(`id`, `name`, `email`, `age`, `address`, `created_at`)입니다.

## 설치

```bash
python -m pip install -r requirements.txt
```

## 사용법

```bash
cd src
python main.py --count 10 --db ../dummy.db --json-out ../dummy_preview.json
```

| 옵션 | 설명 | 기본값 |
| --- | --- | --- |
| `--count` | 생성할 더미 데이터 건수 | `10` |
| `--db` | 데이터를 적재할 SQLite DB 파일 경로 | `dummy.db` |
| `--json-out` | 생성된 데이터를 저장할 JSON 파일 경로 (미지정 시 저장 안 함) | 없음 |

실행하면 `--db`로 지정한 SQLite 파일에 `users` 테이블이 없으면 생성한 뒤 더미 데이터를 삽입하고, `--json-out`을 지정한 경우 같은 데이터를 JSON 배열로 저장합니다.

## 프로젝트 구조

```
src/
  schema.py       # 테이블 스키마 정의 및 SQL 생성 로직 (범용)
  user_schema.py  # 예시 User 스키마와 필드별 더미 값 생성기 (Faker 기반)
  db.py           # SQLite 연결 및 레코드 삽입
  main.py         # CLI 진입점: 데이터 생성 → JSON 저장 → DB 적재
tests/
  test_db.py
  test_main.py
```

## 새로운 스키마 추가하기

1. `src/`에 새 스키마 모듈(예: `order_schema.py`)을 추가하고, `schema.Schema`와 `schema.Field`로 테이블/필드/생성기를 정의합니다.
2. `main.py`에서 사용할 스키마를 교체하거나 CLI 인자로 선택하도록 확장합니다.

## 테스트

```bash
python -m pytest tests/ -q
```
