def get_num_words(text: str) -> int:
  return len(text.split())

def get_char_count(text: str) -> dict[str, int]:
  char_counts = {}
  for char in text.lower():
    if char in char_counts:
      char_counts[char] += 1
    else:
      char_counts[char] = 1
  return char_counts