"""
main.py
--------
This is the "control center" of our program. It ties together
pdf_reader.py (reads the PDF) and tts_engine.py (speaks/saves audio).

Run this file to use the PDF-to-Speech converter:
    python main.py
"""

import os
from pdf_reader import extract_text_from_pdf
from tts_engine import speak_text, save_text_to_audio, list_available_voices


# Folder locations. Keeping these as constants at the top makes it
# easy to change them later without hunting through the whole file.
INPUT_FOLDER = "input"
OUTPUT_FOLDER = "output"


def get_pdf_files():
    """
    Looks inside the input/ folder and returns a list of all
    filenames that end with ".pdf".
    """
    files = os.listdir(INPUT_FOLDER)
    pdf_files = [f for f in files if f.lower().endswith(".pdf")]
    return pdf_files


def choose_pdf_file(pdf_files):
    """
    Shows the user a numbered list of PDF files and asks them
    to pick one by typing its number.

    Returns:
        str: The filename the user chose.
    """
    print("\nPDF files found in 'input/' folder:")
    for index, filename in enumerate(pdf_files):
        print(f"  [{index}] {filename}")

    while True:
        choice = input("\nEnter the number of the PDF you want to convert: ")
        if choice.isdigit() and int(choice) < len(pdf_files):
            return pdf_files[int(choice)]
        print("Invalid choice. Please try again.")


def choose_mode():
    """
    Asks the user whether they want to:
      1) Listen to the PDF immediately (play audio live), or
      2) Save the PDF's speech as an audio file.

    Returns:
        str: "1" or "2"
    """
    print("\nWhat would you like to do?")
    print("  [1] Listen to it now (play audio)")
    print("  [2] Save it as an audio file")

    while True:
        choice = input("Enter 1 or 2: ")
        if choice in ("1", "2"):
            return choice
        print("Invalid choice. Please enter 1 or 2.")


def main():
    """
    The main program flow:
      1. Find PDFs in the input folder.
      2. Ask the user which one to use.
      3. Extract text from it.
      4. Ask whether to play it or save it as audio.
      5. Do the chosen action.
    """
    print("=== Offline PDF to Speech Converter ===")

    # Make sure the input/output folders actually exist.
    os.makedirs(INPUT_FOLDER, exist_ok=True)
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    # Step 1: Find available PDFs.
    pdf_files = get_pdf_files()

    if not pdf_files:
        print(f"\nNo PDF files found in the '{INPUT_FOLDER}/' folder.")
        print("Please add a .pdf file there and run this program again.")
        return  # Stop the program early since there's nothing to do.

    # Step 2: Let the user pick one.
    chosen_file = choose_pdf_file(pdf_files)
    pdf_path = os.path.join(INPUT_FOLDER, chosen_file)

    # Step 3: Extract the text.
    print(f"\nReading text from '{chosen_file}'...")
    text = extract_text_from_pdf(pdf_path)

    if not text.strip():
        print("No readable text was found in this PDF.")
        print("(It might be a scanned/image-only PDF, which needs OCR.)")
        return

    print(f"Extracted {len(text)} characters of text.")

    # Step 4: Ask what to do with the text.
    mode = choose_mode()

    # Step 5: Act on the user's choice.
    if mode == "1":
        print("\nSpeaking now... (press Ctrl+C to stop early)")
        speak_text(text)
        print("Done speaking!")
    else:
        # Build an output filename based on the original PDF's name.
        base_name = os.path.splitext(chosen_file)[0]
        output_path = os.path.join(OUTPUT_FOLDER, base_name + ".mp3")

        print(f"\nConverting to speech and saving as '{output_path}'...")
        save_text_to_audio(text, output_path)
        print("Done! Your audio file is ready in the output/ folder.")


# This special check means: "Only run main() if this file is being
# run directly (python main.py), NOT if it's imported by another file."
if __name__ == "__main__":
    main()
