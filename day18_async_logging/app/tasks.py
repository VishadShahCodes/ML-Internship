import asyncio
from app.logger import logger

async def make_tea() -> None:
    logger.info('tea started')
    await asyncio.sleep(3)
    logger.info('tea ready')

async def make_toast() -> None:
    logger.info('toast started')
    await asyncio.sleep(2)
    logger.info('toast ready')
