"""
pdf_reader.py
--------------
This module is responsible for ONE job only: reading a PDF file
and extracting the text from it.

We use PyMuPDF (imported as "fitz") because it is fast, free,
and works completely offline.
"""

import fitz  # This is the PyMuPDF library. Install with: pip install PyMuPDF


def extract_text_from_pdf(pdf_path):
    """
    Opens a PDF file and extracts all the text from every page.

    Parameters:
        pdf_path (str): The path to the PDF file we want to read.

    Returns:
        str: All the text found in the PDF, combined into one big string.
    """

    # Step 1: Open the PDF file. This returns a "document" object
    # that represents the whole PDF (all pages, images, text, etc.)
    document = fitz.open(pdf_path)

    # Step 2: Create an empty string to collect text from every page.
    full_text = ""

    # Step 3: Loop through every page in the document, one at a time.
    for page_number in range(len(document)):
        page = document[page_number]          # Get the current page object
        page_text = page.get_text()           # Extract text from that page
        full_text += page_text + "\n"         # Add it to our running total

    # Step 4: Close the document to free up memory/resources.
    document.close()

    # Step 5: Return everything we collected.
    return full_text


def extract_text_page_by_page(pdf_path):
    """
    Same as above, but instead of returning one big string,
    it returns a LIST of strings — one string per page.

    This is useful if you want to convert page-by-page later
    (for example: "Reading page 1 of 10...").

    Parameters:
        pdf_path (str): The path to the PDF file.

    Returns:
        list: A list where each item is the text of one page.
    """
    document = fitz.open(pdf_path)
    pages_text = []

    for page_number in range(len(document)):
        page = document[page_number]
        pages_text.append(page.get_text())

    document.close()
    return pages_text
