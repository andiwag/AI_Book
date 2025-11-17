import argparse
from pipeline import generate_book
from utils import *
from pdf_export import save_book_as_pdf

def main():
    parser = argparse.ArgumentParser(description="AI Book Generator")
    parser.add_argument("topic", type=str, help="Book topic")
    args = parser.parse_args()

    path_root = os.path.join("finished_books", args.topic.replace(" ", "_") + ".txt")
    os.makedirs(path_root, exist_ok=True)

    title, book = generate_book(args.topic)

    print("\n=== BOOK GENERATED ===\n")
    print("TITLE:", title)
    print("\nCHAPTERS:")
    for ch_title in book.keys():
        print("-", ch_title)

    save_book_as_json(title, book, path_root=path_root)
    print("\nSaved as book.json\n")

    save_book_as_md(title, book, path_root=path_root)
    print("\nSaved as book.md\n")
    
    #title, book = load_book_from_json()
    save_book_as_pdf(title, book, "book.pdf")
    print("\nPDF saved as book.pdf\n")

if __name__ == "__main__":
    main()
