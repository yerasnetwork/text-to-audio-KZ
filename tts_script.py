"""
Standalone TTS script — generates and opens an MP3 file.
1. Put your text between the quotes below.
2. Set the language code.
3. Run:  python tts_script.py
"""

from gtts import gTTS
import os

# ── Insert your text between the quotes ───────────────────
text = ""

# Language code:  "en" = English | "ru" = Russian | "kk" = Kazakh
lang = "en"

# Output file name
output_file = "output.mp3"
# ──────────────────────────────────────────────────────────


def main():
    if not text.strip():
        print("Error: 'text' is empty. Please add your text between the quotes.")
        return

    if len(text) > 1000:
        print(f"Error: text is {len(text)} characters — maximum is 1000.")
        return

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
