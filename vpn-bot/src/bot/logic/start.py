"""This file represents a start logic."""
from uuid import uuid4

from dishka.integrations.aiogram import FromDishka, inject
from aiogram import Router, types
from aiogram.filters import CommandStart
from src.db.database import Database
from ..clients.http.remnawave import RemnawaveClient
from ...db.repositories import SubscriptionRepo

start_router = Router(name='start')


@start_router.message(CommandStart())
@inject
async def start_handler(
    message: types.Message,
    db: FromDishka[Database],
    rw_client: FromDishka[RemnawaveClient],
):
    """Start command handler."""
    user = message.from_user
    referal_link = (
        message.text.split()[1] if len(message.text.split()) > 1 else None
    )
    data = ''
    try:
        resp = await rw_client.create_user(
            username=str(message.from_user.id),
        )
        data = resp[1]

        user = await db.user_repo.new(
            tg_user_id=user.id,
            username=user.username,
            last_name=user.last_name,
            first_name=user.first_name,
            referal_link=referal_link,
        )
        await db.subscription_repo.new(
            user_id=user.id,
            vpn_key=data['subscriptionUrl'],
            vpn_id=data['uuid'],
            creation_time=data['createdAt'],
            subscription_date=data['expireAt'],
        )
    except Exception as err:
        print(err)

    await message.answer(
        text=data['subscriptionUrl'],
    )
