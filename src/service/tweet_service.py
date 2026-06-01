class TweetService:
  def __init__(self, client):
    self.client = client

  def publish(self, text: str):
    self.client.create_tweet(text=text)