import tweepy
from config.config import (
  API_KEY,
  API_SECRET,
  ACCESS_TOKEN,
  ACCESS_TOKEN_SECRET
)

def create_client():
  return tweepy.Client(
    consumer_key=API_KEY,
    consumer_secret=API_SECRET,
    access_token=ACCESS_TOKEN,
    access_token_secret=ACCESS_TOKEN_SECRET
  )
