import asyncio
from dishka import Provider, Scope, provide
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession

from src.db import Database


class SubscriptionWorkerProvider(Provider):
    @provide(scope=Scope.APP)
    async def start_worker(self, engine: AsyncEngine) -> None:
        async def worker_loop():
            while True:
                try:
                    # Создаем сессию внутри воркера
                    async with AsyncSession(
                        bind=engine, autoflush=False
                    ) as session:
                        db = Database(session=session)
                        updated = (
                            await db.subscription_repo.activate_traffic_limits()
                        )
                        if updated:
                            print(f'Activated {updated} subscriptions')
                        await session.commit()
                except Exception as e:
                    print(f'Worker error: {e}')
                await asyncio.sleep(60)

        asyncio.create_task(worker_loop())
