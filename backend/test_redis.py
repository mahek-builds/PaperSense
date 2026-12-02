
import os
from dotenv import load_dotenv
from upstash_redis import Redis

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
