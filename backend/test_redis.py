
import os
from importlib import import_module
from dotenv import load_dotenv

try:
    Redis = import_module("upstash_redis").Redis
except ModuleNotFoundError as e:
    if e.name != "upstash_redis":
        raise
    raise ModuleNotFoundError(
        "The Upstash Redis package is missing. Install it with: "
        "python -m pip install upstash-redis"
    ) from e

load_dotenv()

redis = Redis(
    url=os.getenv("UPSTASH_REDIS_REST_URL"),
    token=os.getenv("UPSTASH_REDIS_REST_TOKEN")
)

try:
    # Check connection
    print("PING:", redis.ping())

    # Write data
    redis.set("papersense:test", "Redis Working")

    # Read data
    result = redis.get("papersense:test")

    print("GET:", result)

    # Check deletion
    redis.delete("papersense:test")

    print("Redis is working successfully!")

except Exception as e:
    print("Redis Error:", e)
