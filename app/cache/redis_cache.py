import redis.asyncio as redis
from app.config import settings
import json

class RedisCache:
    def __init__(self):
        self.client = redis.from_url(settings.REDIS_URL)

    async def set(self, key, value):
        await self.client.set(key, json.dumps(value))

    async def get(self, key):
        data = await self.client.get(key)
        return json.loads(data) if data else None