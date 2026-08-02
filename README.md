# fastapi-starter-template

FastAPI + SQLAlchemy 기반 스타터 템플릿. 도메인 분리형 구조.

## 기술 스택

- Python 3.14
- FastAPI + Uvicorn
- SQLAlchemy 2.0 (async)
- PostgreSQL + asyncpg
- Alembic (마이그레이션)
- Pydantic v2 (pydantic-settings)
- structlog (로깅)
- pytest + httpx (테스트)
- Ruff (린터/포매터)
- uv (패키지 관리)

## 시작하기

```bash
# 의존성 설치
make install

# 초기 설정 (env 복사 + DB 실행 + 마이그레이션)
make setup

# 개발 서버 실행
make dev
```

API 문서: http://localhost:8000/docs

## 프로젝트 구조

```
app/
├── main.py               # FastAPI 앱 진입점
├── config.py             # 환경변수 설정
├── database.py           # DB 엔진, 세션, Base
├── models.py             # 모델 통합 (새 도메인 추가 시 여기에 import)
├── logging.py            # structlog 설정
├── middleware.py          # 요청 로깅 미들웨어 (request_id)
├── exceptions.py         # 공통 예외
├── api/
│   └── v1/router.py      # API 버전별 라우터 등록
└── users/                # 예시 도메인
    ├── router.py
    ├── schemas.py
    ├── models.py
    ├── service.py
    ├── dependencies.py
    └── constants.py
tests/
├── conftest.py
└── users/
    └── test_router.py
```

## 새 도메인 추가

1. `app/posts/` 폴더 생성 (models, schemas, router, service ...)
2. `app/models.py`에 import 추가: `from app.posts.models import Post  # noqa`
3. `app/api/v1/router.py`에 라우터 등록
4. `make migrate-create msg="add posts"` → `make migrate`

## 주요 명령어

| 명령어 | 설명 |
|--------|------|
| `make install` | 의존성 설치 |
| `make setup` | 초기 설정 |
| `make dev` | 개발 서버 실행 |
| `make test` | 테스트 실행 |
| `make lint` | 린트 검사 |
| `make format` | 코드 포매팅 |
| `make db-up` | PostgreSQL 컨테이너 실행 |
| `make db-down` | PostgreSQL 컨테이너 종료 |
| `make migrate` | 마이그레이션 적용 |
| `make migrate-create msg="..."` | 마이그레이션 생성 |

## 환경변수

`.env.example` 참고:

```
APP_NAME="FastAPI App"
DEBUG=true
DATABASE_URL="postgresql+asyncpg://postgres:postgres@localhost:5432/app_db"
CORS_ORIGINS=["http://localhost:3000"]
```
