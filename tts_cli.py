#!/usr/bin/env python3
"""
Offline Text-to-Speech (TTS) using pyttsx3.
Works on Ubuntu, Windows, and macOS.
"""

import argparse
import sys
import platform
import pyttsx3

def list_voices(engine):
    voices = engine.getProperty('voices')
    for i, v in enumerate(voices):
        print(f"[{i}] name={getattr(v, 'name', '')} | id={v.id}")

def get_engine():
    system = platform.system().lower()
    if "windows" in system:
        driver = "sapi5"
    elif "darwin" in system:  # macOS
        driver = "nsss"
    else:
        driver = "espeak"  # Linux / Ubuntu
    return pyttsx3.init(driver)

def main():
    parser = argparse.ArgumentParser(description="Offline TTS (pyttsx3)")
    parser.add_argument("-t", "--text", help="Text to speak")
    parser.add_argument("-f", "--text-file", help="Read text from file")
    parser.add_argument("-o", "--output", help="Save speech to audio file (wav)")
    parser.add_argument("--list-voices", action="store_true", help="List voices")
    args = parser.parse_args()

    engine = get_engine()

    if args.list_voices:
        list_voices(engine)
        return

    text = ""
    if args.text:
        text = args.text
    elif args.text_file:
        with open(args.text_file, "r", encoding="utf-8") as f:
            text = f.read()

    if not text.strip():
        print("❌ No text provided. Use --text or --text-file")
        sys.exit(1)

    if args.output:
        engine.save_to_file(text, args.output)
        engine.runAndWait()
        print(f"✅ Saved to {args.output}")
    else:
        engine.say(text)
        engine.runAndWait()
        print("✅ Done speaking")

if __name__ == "__main__":
    main()
