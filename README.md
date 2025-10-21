# 🗣️ Multilingual Text-to-Speech (English–Tamil)

## Setup Instructions

### Windows
1. Double-click `setup.bat`

### Linux/Mac
1. Open terminal in this folder
2. Run: `chmod +x setup.sh`
3. Run: `./setup.sh`

---
### Manual Setup (Alternative)
1. Create virtual environment: `python -m venv venv`
2. Activate it:
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Run the app: `python tts_app.py`

## Features
- English and Tamil text-to-speech
- English ↔ Tamil translation with speech
- Saves audio files with timestamps
- Clean, modern GUI

---
Developed using gTTS and Google Translate API
