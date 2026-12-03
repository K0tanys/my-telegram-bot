"""Compatibility launcher for the GameFloid Telethon worker.

The worker implementation lives in news.worker. Render can keep using
"python telethon_worker.py" without changing its start command.
"""
import asyncio

from news.worker import main


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        pass
