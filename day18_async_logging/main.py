import asyncio
from app.logger import logger
from app.tasks import make_tea, make_toast

async def main() -> None:
    logger.info('breakfast started')
    await asyncio.gather(make_tea(), make_toast())
    logger.info('breakfast ready')

asyncio.run(main())
