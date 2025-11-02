import asyncio
from aiopath import AsyncPath
from aioshutil import copyfile
from logger import get_logger

logger = get_logger()


async def copy_file(file_path: AsyncPath, output_dir: AsyncPath):
    try:
        if not await file_path.is_file():
            return
        ext = file_path.suffix.lower().strip(".") or "no_extension"
        target_dir = output_dir / ext
        await target_dir.mkdir(parents=True, exist_ok=True)
        target_file = target_dir / file_path.name
        await copyfile(file_path, target_file)
        logger.info(f"Copied: {file_path} → {target_file}")
    except Exception as e:
        logger.error(f"Error copying {file_path}: {e}")


async def read_folder(source_dir: AsyncPath, output_dir: AsyncPath):
    tasks = [
        copy_file(item, output_dir)
        async for item in source_dir.rglob("*")
        if await item.is_file()
    ]
    await asyncio.gather(*tasks, return_exceptions=True)
