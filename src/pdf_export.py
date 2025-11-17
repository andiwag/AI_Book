from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak,
)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfgen.canvas import Canvas


# ----------- HEADER + FOOTER TEMPLATE -----------
def add_page_number(canvas: Canvas, doc):
    canvas.saveState()

    # Header
    canvas.setFont("Helvetica", 10)
    canvas.drawString(inch, letter[1] - 0.75 * inch, doc.title)

    # Footer (with page number)
    page_num = canvas.getPageNumber()
    footer = f"Page {page_num}"
    canvas.drawRightString(letter[0] - inch, 0.75 * inch, footer)

    canvas.restoreState()


# ----------- PDF EXPORT FUNCTION -----------
def save_book_as_pdf(title, book, path="book.pdf"):
    styles = getSampleStyleSheet()

    # Styles
    title_style = styles["Title"]
    chapter_style = ParagraphStyle(
        "ChapterHeading",
        parent=styles["Heading1"],
        spaceBefore=12,
        spaceAfter=6,
    )
    body_style = styles["BodyText"]

    story = []

    # Create doc
    doc = SimpleDocTemplate(
        path,
        pagesize=letter,
        leftMargin=0.75 * inch,
        rightMargin=0.75 * inch,
        topMargin=1 * inch,
        bottomMargin=0.75 * inch,
    )
    doc.title = title

    # ----------- TITLE PAGE -----------
    story.append(Paragraph(title, title_style))
    story.append(Spacer(1, 0.5 * inch))
    story.append(PageBreak())

    # ----------- TABLE OF CONTENTS -----------
    toc = TableOfContents()
    toc.levelStyles = [
        ParagraphStyle(
            name="TOCHeading1",
            fontName="Helvetica",
            fontSize=12,
            leftIndent=20,
            firstLineIndent=-20,
            leading=14,
            spaceBefore=5,
        )
    ]

    story.append(Paragraph("Table of Contents", styles["Heading1"]))
    story.append(Spacer(1, 0.2 * inch))
    story.append(toc)
    story.append(PageBreak())

    # ----------- CHAPTERS -----------
    for chapter_title, text in book.items():

        # Add heading (THIS automatically adds TOC entry on build pass 1)
        heading = Paragraph(chapter_title, chapter_style)
        heading._bookmarkName = chapter_title  # allow TOC linking
        story.append(heading)

        story.append(Spacer(1, 0.2 * inch))

        # Chapter body
        for para in text.split("\n"):
            if para.strip():
                story.append(Paragraph(para, body_style))
                story.append(Spacer(1, 0.1 * inch))

        story.append(PageBreak())

    # ----------- BUILD PDF (TWO PASS) -----------
    # First pass: collect TOC entries
    doc.build(
        story,
        onFirstPage=add_page_number,
        onLaterPages=add_page_number,
    )
