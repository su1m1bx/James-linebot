import random

class QuoteRepository:
  def __init__(self, file_path: str):
    with open(file_path, "r", encoding="utf-8") as f:
      self.lines = [
        line.strip()
        for line in f
        if line.strip()
      ]
    self.unused_lines = self.lines.copy()

  def get_random_quote(self) -> str:
    if not self.unused_lines:
      self.unused_lines = self.lines.copy()
    quote = random.choice(self.unused_lines)
    self.unused_lines.remove(quote)
    return quote