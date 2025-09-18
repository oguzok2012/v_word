from sqlalchemy import Integer, String, ForeignKey, DateTime, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime


from .base import Base


class Subscription(Base):
    """Subscriptions model."""

    __tablename__ = 'subscriptions'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey('users.id'), nullable=False
    )

    vpn_key: Mapped[str] = mapped_column(String(255), nullable=False)
    vpn_id: Mapped[str] = mapped_column(String(255), nullable=False)

    creation_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )
    subscription_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )

    traffic_limit: Mapped[int] = mapped_column(
        Integer, default=0, nullable=False
    )
    traffic_used: Mapped[int] = mapped_column(
        Integer, default=0, nullable=False
    )

    user: Mapped['User'] = relationship(back_populates='subscriptions')

    __table_args__ = (
        Index(
            'ix_subscriptions_subscription_date_traffic_limit',
            'subscription_date',
            'traffic_limit',
        ),
    )
