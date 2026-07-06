# 📖 Offline PDF to Speech Converter

A 100% free, offline PDF-to-Speech converter built in Python.
No internet connection, no API keys, no paid services required.

## Features

- Extracts text from any PDF using **PyMuPDF** (`fitz`)
- Converts text to speech using **pyttsx3** (fully offline TTS engine)
- Choose to either:
  - 🔊 Listen to the PDF out loud immediately, or
  - 💾 Save the speech as an audio file (e.g. `.mp3`)
- Simple command-line interface — no coding needed to use it

## Folder Structure

```
pdf_to_speech/
│
├── main.py           # Program entry point — run this file
├── pdf_reader.py      # Extracts text from PDF files
├── tts_engine.py       # Converts text to speech (play or save)
├── requirements.txt   # List of required Python packages
├── README.md           # This file
│
├── input/               # Put your PDF files here
└── output/             # Generated audio files appear here
```

## Requirements

- Python 3.7 or newer
- Libraries: `PyMuPDF`, `pyttsx3`

**Linux users only:** you may also need the `espeak` system package:
```bash
sudo apt-get install espeak
```

## Setup

1. Clone or download this project folder.

2. (Recommended) Create and activate a virtual environment:
   ```bash
   python -m venv venv
   ```
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

3. Install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```

## How to Use

1. Place one or more `.pdf` files into the `input/` folder.
2. Run the program:
   ```bash
   python main.py
   ```
3. Choose which PDF you want to convert from the list shown.
4. Choose whether to:
   - **Listen now** — the text will be read aloud through your speakers, or
   - **Save as audio file** — an audio file will be created in the `output/` folder.

## How It Works

1. `pdf_reader.py` opens the PDF with PyMuPDF and pulls out all the text, page by page.
2. `tts_engine.py` takes that text and feeds it to your operating system's
   built-in speech engine using `pyttsx3` — this works completely offline
   because it doesn't call any external service.
3. `main.py` connects the two together and provides a simple menu so you don't need to touch any code to use it.

## Common Issues

| Problem | Likely Cause | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'fitz'` | PyMuPDF not installed correctly | Run `pip install PyMuPDF` (not `pip install fitz`) |
| No sound plays on Linux | Missing speech engine | Run `sudo apt-get install espeak` |
| "No PDF files found" | `input/` folder is empty | Add a `.pdf` file to the `input/` folder |
| "No readable text was found" | PDF is scanned/image-only | This tool only reads real text, not text inside images (would need OCR) |

## License

Free to use, modify, and share for personal or educational purposes.
