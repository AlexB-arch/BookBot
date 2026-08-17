import sys

from stats import get_num_words, get_char_count, chars_dict_to_sorted_list

def get_book_text(file_path: str) -> str:
  with open(file_path) as file:
    file_content = file.read()
  return file_content

def print_report(file_path: str, num_words: int, sorted_char_counts: list[tuple[str, int]]) -> None:
  print("============ BOOKBOT ============")
  print(f"Analyzing book found at {file_path}...")
  print("----------- Word Count ----------")
  print(f"Found {num_words} total words")
  print("--------- Character Count -------")
  for char, count in sorted_char_counts:
    if char.isalpha():
      print(f"{char}: {count}")
  print("============= END ===============")

def main():
  if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
  file_path = sys.argv[1]
  book_text = get_book_text(file_path)
  num_words = get_num_words(book_text)
  char_counts = get_char_count(book_text)
  sorted_char_counts = chars_dict_to_sorted_list(char_counts)
  print_report(file_path, num_words, sorted_char_counts)

main()