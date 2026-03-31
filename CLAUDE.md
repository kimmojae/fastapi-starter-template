# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
make dev              # 개발 서버 (uvicorn --reload)
make test             # pytest -v
make lint             # ruff check app/ tests/
make format           # ruff format app/ tests/
make db-up            # PostgreSQL 컨테이너 실행
make db-down          # PostgreSQL 컨테이너 종료
make migrate          # alembic upgrade head
make migrate-create msg="..."  # alembic revision --autogenerate
make setup            # 초기 설정 (env 복사 + DB + 마이그레이션)
```

단일 테스트 실행:
```bash
uv run pytest tests/users/test_router.py::test_create_user -v
```

## Architecture

도메인 분리형 구조. 각 도메인은 `app/{domain}/` 아래에 독립적인 패키지로 구성.

### 도메인 패키지 구조

```
app/{domain}/
├── router.py         # APIRouter 엔드포인트
├── schemas.py        # Pydantic 스키마 (UserRead, UserCreate, UserUpdate)
├── models.py         # SQLAlchemy ORM 모델
├── service.py        # 비즈니스 로직 (순수 async 함수)
├── dependencies.py   # 라우트 의존성 (get_user_or_404 등)
└── constants.py      # 도메인 상수
```

### 핵심 연결 구조

- **모델 등록**: 새 도메인의 모델은 반드시 `app/models.py`에 import 추가 → Alembic이 이 파일을 통해 모든 모델을 인식
- **라우터 등록**: `app/api/v1/router.py`에 도메인 라우터를 include → `app/main.py`는 건드릴 필요 없음
- **DB 세션**: `app/database.py`의 `SessionDep` 타입 별칭을 라우터에서 사용
- **로깅**: `app/logging.py`에서 structlog 설정. DEBUG=true면 컬러 콘솔, false면 JSON 출력. `app/middleware.py`의 RequestLoggingMiddleware가 모든 요청에 request_id를 자동 바인딩

### 새 도메인 추가 시

1. `app/{domain}/` 폴더 생성 (router, schemas, models, service, dependencies)
2. `app/models.py`에 `from app.{domain}.models import Model  # noqa: F401` 추가
3. `app/api/v1/router.py`에 `v1_router.include_router({domain}_router)` 추가
4. `make migrate-create msg="add {domain}"` → `make migrate`

### 네이밍 컨벤션

- 스키마: `{Model}Read` (응답), `{Model}Create` (POST), `{Model}Update` (PATCH)
- 의존성: `get_{model}_or_404` → `{Model}Dep = Annotated[{Model}, Depends(...)]`
- 서비스: 클래스 없이 순수 async 함수 (`get_users`, `create_user`, `update_user`, `delete_user`)

### 테스트

- `tests/{domain}/` 아래에 도메인별 테스트 파일
- `tests/conftest.py`에서 SQLite in-memory DB + AsyncClient fixture 제공
- 테스트에서 DB 세션은 `app.dependency_overrides[get_session]`으로 주입
- 통합 테스트 (router) 기본, 필요 시 단위 테스트 (service) 추가

### 기술 스택 버전 규칙

- SQLAlchemy 2.0 스타일: `DeclarativeBase`, `Mapped`, `mapped_column` (declarative_base() 사용 금지)
- Pydantic v2: `model_config = ConfigDict(...)`, `model_dump()` (class Config, .dict() 사용 금지)
- FastAPI lifespan: `asynccontextmanager` 기반 (on_event 사용 금지)
- Alembic async 템플릿 사용
