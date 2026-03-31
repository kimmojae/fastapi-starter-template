from app.database import SessionDep
from app.exceptions import NotFoundError
from app.users import service
from app.users.models import User


async def get_user_or_404(user_id: int, session: SessionDep) -> User:
    user = await service.get_user_by_id(session, user_id)
    if not user:
        raise NotFoundError(detail=f"User {user_id} not found")
    return user
