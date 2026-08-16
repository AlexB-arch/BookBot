from stats import get_num_words

def get_book_text(file_path: str) -> str:
  with open(file_path) as file:
    file_content = file.read()
  return file_content

def main():
  file_path = './books/frankenstein.txt'
  book_text = get_book_text(file_path)
  num_words = get_num_words(book_text)
  print(f"Found {num_words} total words")

main()