from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy import update, select

from ..models import Subscription


class SubscriptionRepo:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def new(
        self,
        user_id: int,
        vpn_key: str,
        vpn_id: str,
        creation_time: str,
        subscription_date: str,
    ) -> None:
        stmt = insert(Subscription).values(
            user_id=user_id,
            vpn_key=vpn_key,
            vpn_id=vpn_id,
            creation_time=datetime.fromisoformat(creation_time),
            subscription_date=datetime.fromisoformat(subscription_date),
        )
        await self.session.execute(stmt)
        await self.session.flush()

    async def activate_traffic_limits(self):
        now = datetime.utcnow()
        stmt = (
            update(Subscription)
            .where(
                Subscription.subscription_date <= now,
                Subscription.traffic_limit == 0,
            )
            .values(traffic_limit=1)
            .execution_options(synchronize_session='fetch')
        )
        result = await self.session.execute(stmt)
        await self.session.commit()
        return result.rowcount

    async def get_user_subscription(self, user_id: int) -> Subscription | None:
        pass
        # здесь join надо и передавать другое
        # now = datetime.utcnow()
        # stmt = (
        #     select(Subscription)
        #     .where(
        #         Subscription.user_id == user_id,
        #         Subscription.traffic_limit > 0,
        #         Subscription.subscription_date >= now,
        #     )
        #     .order_by(Subscription.subscription_date.desc())
        # )
        # result = await self.session.execute(stmt)
        # return result.scalars().first()
