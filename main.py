from stats import convert, char_count, end_report
import sys

print(sys.argv)

def get_book_text(path):
    with open(path) as f:
        return f.read()
    

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    path = sys.argv[1]
    text = get_book_text(path)
    count = convert(text)
    chars_dict = char_count(text)
    report = end_report(chars_dict)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found {path}")

    print("----------- Word Count ----------")
    print(f"Found {count} total words")

    print("--------- Character Count -------")
    
    for item in report:
        print(f"{item['char']}: {item['num']}")

    print("============= END ===============")


    

main()