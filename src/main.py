import time
import tweepy

from twitter_client import create_client
from quote_repository import QuoteRepository
from tweet_service import TweetService

client = create_client()

repository = QuoteRepository("../data/lines.txt")
tweet_service = TweetService(client)

while True:
    try:
        line = repository.get_random_line()

        tweet_service.publish(line)

        print(f"트윗 성공: {line}")

    except tweepy.TweepyException as e:
        print(f"트윗 실패: {e}")

    time.sleep(2 * 60 * 60)