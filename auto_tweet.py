import tweepy
import time
import random
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET=os.getenv("API_SECRET")
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")
ACCESS_TOKEN_SECRET = os.getenv("ACCESS_TOKEN_SECRET")

client = tweepy.Client(
    consumer_key=API_KEY,
    consumer_secret=API_SECRET,
    access_token=ACCESS_TOKEN,
    access_token_secret=ACCESS_TOKEN_SECRET
)

with open("lines.txt", "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

unused_lines = lines.copy()

while True:
    if not unused_lines:
        unused_lines = lines.copy()
    line = random.choice(lines) 
    try:
        response = client.create_tweet(text=line)
        print(f"트윗 성공: {line}")
    except tweepy.TweepyException as e:
        print(f"에러 발생: {e}")
        break

    time.sleep(2*60*60)