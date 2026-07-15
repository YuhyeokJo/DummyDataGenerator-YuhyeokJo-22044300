# CLAUDE.md

이 파일은 Claude Code가 이 저장소에서 작업할 때 참고하는 안내 문서입니다.

## 프로젝트 개요

테스트용 JSON 더미 데이터를 생성해 연결된 DB(현재 SQLite)에 적재하는 PoC. Python 3 기반이며 외부 의존성은 `Faker`(더미 값 생성)와 `pytest`(테스트)뿐입니다.

## 아키텍처

- `src/schema.py`: 테이블/필드/생성기를 표현하는 범용 `Schema`, `Field` 데이터클래스. CREATE TABLE / INSERT SQL을 스스로 생성한다.
- `src/user_schema.py`: 예시 도메인(`users`)에 대한 `Schema` 인스턴스와 Faker 기반 필드별 값 생성기.
- `src/db.py`: SQLite 연결 컨텍스트 매니저와 `insert_rows()` — 스키마의 CREATE TABLE 실행 후 rows를 삽입.
- `src/main.py`: CLI 진입점. `generate_records()`로 레코드를 한 번만 생성한 뒤, 동일한 데이터를 DB 삽입과 JSON 저장에 함께 사용한다.

## 중요한 설계 원칙

- **데이터는 한 번만 생성한다.** JSON 출력과 DB 적재본이 서로 다른 무작위 값이 되지 않도록, `main.py`는 레코드를 한 번 생성해 두 용도로 재사용한다. 새로운 출력 경로를 추가할 때도 이 원칙을 유지할 것.
- **`id`는 스키마에 포함하지 않는다.** `Schema.create_table_sql()`이 `id INTEGER PRIMARY KEY AUTOINCREMENT`를 자동으로 붙이므로, 개별 스키마 정의(`user_schema.py` 등)에는 `id` 필드를 넣지 않는다.
- **스키마 확장은 `Field`/`Schema` 조합으로.** 새 엔티티가 필요하면 `schema.py`를 수정하지 말고 `user_schema.py`처럼 새 모듈에서 `Schema`/`Field`를 조합해 정의한다.

## 개발 명령어

```bash
python -m pip install -r requirements.txt   # 의존성 설치
python -m pytest tests/ -q                  # 테스트 실행
cd src && python main.py --count 10 --db ../dummy.db --json-out ../dummy_preview.json  # 실행
```

## 테스트 작성 시 유의사항

- 테스트는 `tmp_path`로 임시 SQLite 파일을 사용해 실제 파일시스템에 흔적을 남기지 않는다.
- 이메일은 `Faker().unique.email`로 생성되므로, 동일 프로세스 내에서 대량 생성 시 유일성 캐시가 누적된다. 대량 생성 테스트를 추가할 경우 이 점을 감안할 것.

## 확장 시 고려사항

- 다른 DB(PostgreSQL 등)로 교체하려면 `db.py`의 `connect()`/`insert_rows()`만 교체하면 되도록 설계되어 있다. `schema.py`가 생성하는 SQL은 표준 SQL에 가깝지만 SQLite 특유의 `AUTOINCREMENT` 구문은 DB별로 조정이 필요하다.
- 여러 스키마를 CLI에서 선택하게 하려면 `main.py`에 `--schema` 같은 인자를 추가하고 스키마 레지스트리(딕셔너리)를 두는 방식을 권장한다.
