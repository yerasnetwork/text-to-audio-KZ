"""
Text-to-Speech Flask server
Run: python app.py
Then open index.html in your browser.
"""

from flask import Flask, request, send_file, jsonify
from flask_cors import CORS
from gtts import gTTS
import io

app = Flask(__name__)
CORS(app)  # Allow requests from the HTML file (file:// or localhost)

SUPPORTED_LANGS = {"en", "ru", "kk"}


@app.route("/api/tts", methods=["POST"])
def text_to_speech():
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    lang = data.get("lang", "en")

    if not text:
        return jsonify({"error": "No text provided"}), 400
    if len(text) > 1000:
        return jsonify({"error": "Text exceeds 1000 character limit"}), 400
    if lang not in SUPPORTED_LANGS:
        lang = "en"

    try:
        tts = gTTS(text=text, lang=lang, slow=False)
        buf = io.BytesIO()
        tts.write_to_fp(buf)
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
