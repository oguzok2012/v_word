import secrets
import string
from datetime import datetime, timedelta
from typing import Dict, Tuple

from src.bot.clients.http.base import BaseAsyncClient


class RemnawaveClient(BaseAsyncClient):
    def __init__(self, base_url: str, api_token: str, exp: int):
        headers = {
            'Authorization': f'Bearer {api_token}',
            'Content-Type': 'application/json',
        }
        self.days = exp
        super().__init__(base_url, headers=headers, ssl=False)

    @staticmethod
    def _generate_password(length: int = 16) -> str:
        alphabet = string.ascii_letters + string.digits + string.punctuation
        return ''.join(secrets.choice(alphabet) for _ in range(length))

    def _default_expire(self, days: int | None = None) -> str:
        days = days or self.days
        return (datetime.utcnow() + timedelta(days=days)).isoformat() + 'Z'

    async def create_user(
        self,
        username: str,
        status: str = 'ACTIVE',
        description: str = '',
        email: str = None,
        expire_days: int | None = None,
    ) -> Tuple[int, Dict]:
        json_payload = {
            'username': username,
            'status': status,
            'trojanPassword': self._generate_password(),
            'ssPassword': self._generate_password(),
            'trafficLimitBytes': 0,
            'trafficLimitStrategy': 'NO_RESET',
            'description': description,
            'email': email,
            'hwidDeviceLimit': 0,
            'activeInternalSquads': [],
            'expireAt': self._default_expire(expire_days),
        }
        status_code, data = await self._make_request(
            'POST', '/api/users', json=json_payload
        )
        return status_code, data['response']
