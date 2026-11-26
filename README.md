# Text-to-Audio KZ

A multilingual **Text-to-Speech** web application with MP3 download support. Built with HTML5, Tailwind CSS, Vanilla JavaScript, and a Python/Flask backend.

Supports **Kazakh 🇰🇿**, **Russian 🇷🇺**, and **English 🇺🇸**.

---

## Features

- **Live playback** via the browser's Web Speech API
- **Download as MP3** via a Python/Flask + edge-tts backend
- **Multilingual UI** — all labels, placeholders, and warnings switch language instantly
- **Voice selection** — filters system voices by chosen language
- **500-character limit** with a real-time counter and inline validation
- **Clean Apple-style design** — responsive for mobile and desktop
- **Standalone Python script** for generating MP3s from the command line

---

## Project Structure

```
text-to-audio-KZ/
├── index.html        # Frontend — single-file web app
├── app.py            # Flask backend — generates & serves MP3 files
├── tts_script.py     # Standalone CLI script for quick MP3 generation
├── audiosave/        # All generated MP3 files land here
└── requirements.txt  # Python dependencies
```

---

##  Getting Started

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Start the backend server

```bash
python app.py
```

You should see:
```
=============================================
  TTS server running → http://localhost:5000
  Open index.html in your browser.
  Press Ctrl+C to stop.
=============================================
```

### 3. Open the app

Open `index.html` directly in **Chrome** or **Edge**.

> Firefox is supported for playback, but MP3 download requires Chrome or Edge.

---

##  How It Works

### Frontend (`index.html`)

The UI is a single self-contained HTML file with no build step required.

| Component | How it works |
|---|---|
| **Language switcher** | iOS-style segmented control. Switching language updates every label, placeholder, warning, and button text instantly via a JavaScript `i18n` object. |
| **Textarea + counter** | An `oninput` handler counts characters in real time. If the count exceeds 500, the counter turns red, a localized warning appears, and the Play/Download buttons are disabled. |
| **Voice selector** | On page load, `window.speechSynthesis.getVoices()` fetches all voices installed on the system. The dropdown filters them by the active language's BCP-47 prefix (`en`, `ru`, `kk`). If no matching voices exist, all voices are shown with an amber notice. |
| **Play button** | Creates a `SpeechSynthesisUtterance`, assigns the selected voice and language, and calls `speechSynthesis.speak()`. While speaking, the button shows an animated 5-bar waveform and is disabled. |
| **Stop button** | Calls `speechSynthesis.cancel()` immediately. |
| **Save as MP3** | Sends a `POST` request to the Flask backend (`http://localhost:5000/api/tts`) with the text and language code. The response is an MP3 blob which is downloaded automatically via a temporary `<a>` element. While waiting, the button shows a spinner. If the server is unreachable, a localized error banner appears. |

### Backend (`app.py`)

A minimal **Flask** server with a single endpoint:

```
POST /api/tts
Content-Type: application/json

{ "text": "Hello world", "lang": "en" }
```

**Flow:**
1. Validates the request — checks for empty text and the 500-character limit.
2. Passes the text to **edge-tts** (Microsoft Edge's neural voices), which streams back an MP3. gTTS/Google Translate TTS has no Kazakh voice, so this backend is required for `kk`.
3. Saves a copy to `audiosave/speech_1.mp3` (then `speech_2.mp3`, …) next to the script.
4. Returns the audio as a downloadable `audio/mpeg` response (browser saves it to its own Downloads folder too).

**CORS** is enabled via `flask-cors` so the HTML file can call the API whether opened from `file://` or a local server.

### Standalone Script (`tts_script.py`)

For quick MP3 generation without opening the browser:

1. Open `tts_script.py`
2. Fill in the `text` and `lang` variables:
   ```python
   text = "Сәлеметсіз бе, бұл менің мәтінім."
   lang = "kk"   # en | ru | kk
   ```
3. Run:
   ```bash
   python tts_script.py
   ```
4. `audiosave/output_1.mp3` (then `output_2.mp3`, …) is saved and opened automatically.

---

##  Language Codes

| Language | Code |
|---|---|
| English | `en` |
| Russian | `ru` |
| Kazakh | `kk` |

---

##  Tech Stack

| Layer | Technology |
|---|---|
| Frontend | HTML5, Tailwind CSS (CDN), Vanilla JavaScript |
| Browser TTS | Web Speech API (`window.speechSynthesis`) |
| Backend | Python, Flask, flask-cors |
| MP3 generation | edge-tts (Microsoft Edge neural voices) |

---

## ⚠️ Notes

- The **Play** button works fully offline (uses browser's built-in voices).
- The **Save as MP3** button requires an internet connection (edge-tts calls Microsoft's service) and the Flask server to be running.
- Kazakh voice availability in the browser depends on the operating system. If no Kazakh voices are installed, all available voices are shown as a fallback.
