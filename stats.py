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

def sort_on(char_count: tuple[str, int]) -> int:
  return char_count[1]

def chars_dict_to_sorted_list(char_counts: dict[str, int]) -> list[tuple[str, int]]:
  char_count_list = []
  for char in char_counts:
    char_count_list.append((char, char_counts[char]))
  return sorted(char_count_list, reverse=True, key=sort_on)