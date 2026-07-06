"""
tts_engine.py
--------------
This module is responsible for ONE job only: converting text into
speech (audio) using pyttsx3 — a completely offline text-to-speech
library. No internet, no API key, no cost.
"""

import pyttsx3  # Install with: pip install pyttsx3


def speak_text(text, rate=170, volume=1.0, voice_index=None):
    """
    Speaks the given text out loud through your computer's speakers.
    (Does NOT save to a file — just plays it live.)

    Parameters:
        text (str): The text to be spoken.
        rate (int): How fast the voice speaks (words per minute). Default 170.
        volume (float): Volume level from 0.0 (silent) to 1.0 (full volume).
        voice_index (int or None): Which system voice to use (0, 1, 2...).
                                    None = use the default voice.
    """

    # Step 1: Initialize the text-to-speech engine.
    # This connects to your operating system's built-in speech engine
    # (SAPI5 on Windows, NSSpeechSynthesizer on macOS, espeak on Linux).
    engine = pyttsx3.init()

    # Step 2: Configure speaking speed.
    engine.setProperty('rate', rate)

    # Step 3: Configure volume.
    engine.setProperty('volume', volume)

    # Step 4: Optionally switch to a different installed voice
    # (e.g. a male or female voice, if your system has more than one).
    if voice_index is not None:
        voices = engine.getProperty('voices')
        engine.setProperty('voice', voices[voice_index].id)

    # Step 5: Queue up the text to be spoken.
    engine.say(text)

    # Step 6: Actually process the queue and play the audio.
    # Nothing is spoken until runAndWait() is called.
    engine.runAndWait()

    # Step 7: Clean up the engine so it doesn't stay locked/running.
    engine.stop()


def save_text_to_audio(text, output_path, rate=170, volume=1.0, voice_index=None):
    """
    Converts text into speech and SAVES it as an audio file
    (e.g. .mp3 or .wav) instead of playing it immediately.

    Parameters:
        text (str): The text to convert.
        output_path (str): Where to save the audio file, e.g. "output/book.mp3"
        rate (int): Speaking speed.
        volume (float): Volume level (0.0 to 1.0).
        voice_index (int or None): Which system voice to use.
    """

    engine = pyttsx3.init()
    engine.setProperty('rate', rate)
    engine.setProperty('volume', volume)

    if voice_index is not None:
        voices = engine.getProperty('voices')
        engine.setProperty('voice', voices[voice_index].id)

    # save_to_file() queues the text and tells the engine to write
    # the result to a file instead of playing it through speakers.
    engine.save_to_file(text, output_path)

    # runAndWait() is still required — it triggers the actual
    # processing and writing of the audio file to disk.
    engine.runAndWait()
    engine.stop()


def list_available_voices():
    """
    Prints out all voices installed on your system, along with their
    index number. Useful for picking a voice_index to use above.
    """
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')

    for index, voice in enumerate(voices):
        print(f"Index {index}: {voice.name} ({voice.id})")

    engine.stop()
