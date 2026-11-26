"""
Text-to-Speech Flask server
Run: python app.py
Then open index.html in your browser.
"""

from flask import Flask, request, send_file, jsonify
from flask_cors import CORS
import asyncio
import edge_tts
import io
import os

app = Flask(__name__)
CORS(app)  # Allow requests from the HTML file (file:// or localhost)

VOICES = {
    "en": "en-US-JennyNeural",
    "ru": "ru-RU-SvetlanaNeural",
    "kk": "kk-KZ-AigulNeural",
}

SAVE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audiosave")


async def _synthesize(text, voice):
    buf = io.BytesIO()
    async for chunk in edge_tts.Communicate(text, voice).stream():
        if chunk["type"] == "audio":
            buf.write(chunk["data"])
    buf.seek(0)
    return buf


def _next_save_path(base="speech", ext="mp3"):
    os.makedirs(SAVE_DIR, exist_ok=True)
    n = 1
    while os.path.exists(os.path.join(SAVE_DIR, f"{base}_{n}.{ext}")):
        n += 1
    return os.path.join(SAVE_DIR, f"{base}_{n}.{ext}")


@app.route("/api/tts", methods=["POST"])
def text_to_speech():
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    lang = data.get("lang", "en")

    if not text:
        return jsonify({"error": "No text provided"}), 400
    voice = VOICES.get(lang, VOICES["en"])

    try:
        buf = asyncio.run(_synthesize(text, voice))

        with open(_next_save_path(), "wb") as f:
            f.write(buf.getvalue())
        buf.seek(0)

        return send_file(
            buf,
            mimetype="audio/mpeg",
            as_attachment=True,
            download_name="speech.mp3",
        )
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500


if __name__ == "__main__":
    print("=" * 45)
    print("  TTS server running -> http://localhost:5000")
    print("  Open index.html in your browser.")
    print("  Press Ctrl+C to stop.")
    print("=" * 45)
    app.run(debug=False, port=5000)
