import os
import redis
from django.conf import settings

REDIS_URL = getattr(settings, "REDIS_URL", "redis://localhost:6379/0")
redis_client = redis.from_url(REDIS_URL, decode_responses=True)


def _key(email):
    return f"confirmation_code:{email}"


def save_confirmation_code(email: str, code: str, ttl_seconds: int = 60 * 5):
    key = _key(email)
    redis_client.setex(key, ttl_seconds, code)


def verify_and_delete_code(email: str, code: str) -> bool:
    key = _key(email)
    stored = redis_client.get(key)
    if not stored:
        return False
    if stored == code:
        redis_client.delete(key)
        return True
    return False
