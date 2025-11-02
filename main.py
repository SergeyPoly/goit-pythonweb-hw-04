import asyncio
from aiopath import AsyncPath
from argparse import ArgumentParser
from logger import get_logger
from file_ops import read_folder


logger = get_logger()


async def main():
    parser = ArgumentParser(description="Asynchronous file sorter by extension")
    parser.add_argument(
        "--source", "-s", required=True, help="Path to the source folder"
    )
    parser.add_argument(
        "--output", "-o", required=True, help="Path to the destination folder"
    )

    args = parser.parse_args()

    source_dir = AsyncPath(args.source)
    output_dir = AsyncPath(args.output)

    if not await source_dir.exists():
        logger.error(f"Source folder '{source_dir}' does not exist.")
        return

    if not await output_dir.exists():
        await output_dir.mkdir(parents=True, exist_ok=True)

    logger.info(f"Start sorting files from {source_dir} to {output_dir}")
    await read_folder(source_dir, output_dir)
    logger.info("Sorting completed successfully!")


if __name__ == "__main__":
    asyncio.run(main())
