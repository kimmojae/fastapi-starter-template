"""모든 도메인 모델을 import하여 Base.metadata에 등록합니다.

새 도메인 추가 시 여기에 import 한 줄을 추가하세요.
"""

from app.users.models import User  # noqa: F401
