import aiohttp


class BaseAsyncClient:
    def __init__(self, base_url: str, headers: dict = None, ssl: bool = True):
        self.base_url = base_url.rstrip('/')
        self.session = aiohttp.ClientSession(
            headers=headers, connector=aiohttp.TCPConnector(ssl=ssl)
        )

    async def _make_request(self, method: str, path: str, **kwargs):
        url = f'{self.base_url}{path}'
        async with self.session.request(method, url, **kwargs) as resp:
            try:
                data = await resp.json()
            except aiohttp.ContentTypeError:
                data = await resp.text()
            return resp.status, data

    async def close(self):
        await self.session.close()
