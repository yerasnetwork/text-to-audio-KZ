"""
Standalone TTS script — generates and opens an MP3 file.
1. Put your text between the quotes below.
2. Set the language code.
3. Run:  python tts_script.py

Each run saves a NEW numbered file (output_1.mp3, output_2.mp3, output_3.mp3, ...)
instead of overwriting the previous one.
"""

from gtts import gTTS
import os

# ── Insert your text between the quotes ───────────────────
text = ""

# Language code:  "en" = English | "ru" = Russian | "kk" = Kazakh
lang = "en"

# Output file base name (a number is appended automatically)
output_base = "output"
# ──────────────────────────────────────────────────────────


def next_output_path(base, ext="mp3"):
    n = 1
    while os.path.exists(f"{base}_{n}.{ext}"):
        n += 1
    return f"{base}_{n}.{ext}"


def main():
    if not text.strip():
        print("Error: 'text' is empty. Please add your text between the quotes.")
        return

    if len(text) > 1000:
        print(f"Error: text is {len(text)} characters — maximum is 1000.")
        return

    output_file = next_output_path(output_base)

    print(f"Language : {lang}")
    print(f"Text     : {text[:80]}{'...' if len(text) > 80 else ''}")
    print("Generating MP3…")

    tts = gTTS(text=text, lang=lang, slow=False)
    tts.save(output_file)

    abs_path = os.path.abspath(output_file)
    print(f"Saved    : {abs_path}")

    # Open the file with the system default media player
    os.startfile(abs_path)
    print("Done — file opened automatically.")


if __name__ == "__main__":
    main()
