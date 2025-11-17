from agents import plan_book, write_chapter, edit_text

def generate_book(topic):
    plan = plan_book(topic)
    title = plan["title"]
    chapters = plan["chapters"]

    final_book = {}

    for c in chapters:
        print(f"Writing: {c['title']}")
        draft = write_chapter(c["title"], c["summary"])

        print(f"Editing: {c['title']}")
        final = edit_text(draft)

        final_book[c["title"]] = final

    return title, final_book
