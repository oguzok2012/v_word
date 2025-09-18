"""Database class with all-in-one features."""

from sqlalchemy.engine.url import URL
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession
from sqlalchemy.ext.asyncio import create_async_engine as _create_async_engine

from .repositories import UserRepo, SubscriptionRepo


def create_async_engine(url: URL | str, debug=False) -> AsyncEngine:
    """Create async engine with given URL.

    :param url: URL to connect
    :param debug: Enable debug
    :return: AsyncEngine
    """
    return _create_async_engine(url=url, echo=debug, pool_pre_ping=True)


class Database:
    """Database class.

    is the highest abstraction level of database and
    can be used in the handlers or any others bot-side functions.
    """

    user_repo: UserRepo
    subscription_repo: SubscriptionRepo

    session: AsyncSession

    def __init__(
        self,
        session: AsyncSession,
        user_repo: UserRepo = None,
        subscription_repo: SubscriptionRepo = None,
    ):
        """Initialize Database class.

        :param session: AsyncSession to use
        :param user: (Optional) User repository
        :param subscription_repo: (Optional) Subscription repository
        """
        self.session = session
        self.user_repo = user_repo or UserRepo(session=session)
        self.subscription_repo = subscription_repo or SubscriptionRepo(
            session=session
        )
