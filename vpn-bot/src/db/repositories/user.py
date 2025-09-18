"""User repository file."""

from sqlalchemy import select, update
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession


from ..models import User


class UserRepo:
    """User repository for CRUD and other SQL queries."""

    def __init__(self, session: AsyncSession):
        """Initialize user repository as for all users or only for one user."""
        self.session = session

    async def new(
        self,
        tg_user_id: int,
        username: str | None = None,
        first_name: str | None = None,
        last_name: str | None = None,
        referal_link: str | None = None,
    ) -> User:
        stmt = (
            insert(User)
            .values(
                tg_user_id=tg_user_id,
                username=username,
                first_name=first_name,
                last_name=last_name,
                referal_link=referal_link,
            )
            .on_conflict_do_nothing(index_elements=['tg_user_id'])
            .returning(User)
        )

        result = await self.session.execute(stmt)
        user = result.scalar_one_or_none()
        if user is None:
            user = await self.session.get(User, tg_user_id)
        await self.session.flush()
        return user
