import os
import json

def save_book_as_md(title, book, path_root):
    path = os.path.join(path_root, "book.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"# {title}\n\n")
        for chapter_title, text in book.items():
            f.write(f"## {chapter_title}\n\n{text}\n\n")

def save_book_as_json(title, book, path_root):
    path = os.path.join(path_root, "book.json")
    data = {"title": title, "chapters": book}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def save_book_as_txt(title, book, path_root):
    path = os.path.join(path_root, "book.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(title + "\n")
        f.write("=" * len(title) + "\n\n")

        for chapter_title, text in book.items():
            f.write(chapter_title + "\n")
            f.write("-" * len(chapter_title) + "\n")
            f.write(text + "\n\n")

def save_book_as_chapters(title, book, path_root):
    os.makedirs(path_root, exist_ok=True)
    for chapter_title, text in book.items():
        filename = chapter_title.replace(" ", "_") + ".txt"
        with open(os.path.join(path_root, filename), "w", encoding="utf-8") as f:
            f.write(text)

def load_book_from_json(path_root):
    path = os.path.join(path_root, "book.json")
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    title = data["title"]
    book = data["chapters"]   # this is a dict: {chapter_title: text}

    return title, book
