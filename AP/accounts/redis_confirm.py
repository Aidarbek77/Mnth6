import redis
from django.conf import settings

redis_client = redis.StrictRedis.from_url(settings.REDIS_URL)

def save_code(email, code):
    redis_client.setex(f"confirm:{email}", 300, code)  # 5 min

def get_code(email):
    code = redis_client.get(f"confirm:{email}")
    if code:
        redis_client.delete(f"confirm:{email}")
        return code.decode()
    return None
