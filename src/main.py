import time
from pathlib import Path

import tweepy

from infrastructure.twitter_client import create_client
from repository.quote_repository import QuoteRepository
from service.tweet_service import TweetService

client = create_client()

base_dir = Path(__file__).resolve().parent.parent
repository = QuoteRepository(base_dir / "data" / "lines.txt")
tweet_service = TweetService(client)

while True:
    try:
        line = repository.get_random_quote()

        tweet_service.publish(line)

        print(f"트윗 성공: {line}")

    except tweepy.TweepyException as e:
        print(f"트윗 실패: {e}")

    time.sleep(2 * 60 * 60)
