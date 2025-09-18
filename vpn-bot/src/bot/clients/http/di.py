from collections.abc import AsyncIterable
from dishka import Provider, Scope, provide

from src.configuration import Configuration
from .remnawave import RemnawaveClient


class RemnawaveProvider(Provider):
    @provide(scope=Scope.APP)
    async def get_client(
        self, conf: Configuration
    ) -> AsyncIterable[RemnawaveClient]:
        client = RemnawaveClient(
            base_url=conf.remnawave.base_url,
            api_token=conf.remnawave.api_token,
            exp=conf.remnawave.default_expire_days,
        )
        try:
            yield client
        finally:
            await client.close()
