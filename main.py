import sys
from stats import count_words, count_chars, chars_dict_to_sorted_list

def get_book_text(path):
    with open(path) as f:
        return f.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]

    text = get_book_text(book_path)

    num_words = count_words(text)
    print(f"Found {num_words} total words")
    print(f"e: {count_chars(text)['e']}")
    print(f"t: {count_chars(text)['t']}")

    sorted_list = chars_dict_to_sorted_list(count_chars(text))

    print(f"--- Begin report of {book_path} ---")
    print(f"{num_words} total words\n")
    for item in sorted_list:
        print(f"The '{item['char']}' character was found {item['num']} times")
    print("--- End report ---")

main()
