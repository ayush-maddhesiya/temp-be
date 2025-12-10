import asyncio
from app.core.config import settings

class AIRequestQueue:
    def __init__(self):
        # Semaphore allows only N concurrent tasks
        self._semaphore = asyncio.Semaphore(settings.MAX_CONCURRENT_AI_REQUESTS)

    async def run_in_queue(self, func, *args, **kwargs):
        """
        Waits for a slot in the queue, then executes the async function.
        """
        async with self._semaphore:
            return await func(*args, **kwargs)

# Global instance
ai_queue = AIRequestQueue()