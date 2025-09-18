from aiogram import Router, F
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from dishka.integrations.aiogram import inject, FromDishka

from src.db.database import Database

get_key_router = Router()


@get_key_router.callback_query(F.data == 'get_key')
@inject
async def get_key_callback(callback, db: FromDishka[Database]):
    user_id = callback.from_user.id

    try:
        subscription = await db.subscription_repo.get_user_subscription(
            user_id
        )

        if not subscription:
            await callback.message.answer('У вас нет активной подписки.')
            return

        message_text = (
            '🔑 Ваши данные подписки:\n\n'
            f'📎 Ссылка: {subscription.vpn_key}\n'
            f"📅 Дата окончания: {subscription.subscription_date.strftime('%d.%m.%Y %H:%M')}"
        )

        await callback.message.answer(message_text)
        await callback.answer()

    except Exception as e:
        print(f'Error: {e}')
        await callback.message.answer('Ошибка при получении данных.')
        await callback.answer()


@get_key_router.message()
@inject
async def send_get_key_button(message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text='Получить ключ VPN', callback_data='get_key'
                )
            ]
        ]
    )
    await message.answer(
        'Нажмите, чтобы получить ключ:', reply_markup=keyboard
    )
