# 🌐 Language Translator

A modern, responsive web-based language translation app built with **Flask** and **Python**. Powered by Google Translate via the `deep-translator` library, it provides fast and accurate translations directly in your browser.

---

## ✨ Features

- **7 Languages Supported** — English, Hindi, Marathi, French, Spanish, Japanese, and German
- **Clean, Card-Based UI** — Responsive layout that works on both desktop and mobile
- **Real-Time Feedback** — Animated loading state while translating
- **Character Counter** — Tracks input length up to 5,000 characters
- **Copy to Clipboard** — One-click button to copy translated output
- **Toast Notifications** — User-friendly alerts for actions and errors
- **Language Swap Button** — Quick UI control to switch source and target languages

---

## 🖥️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python, Flask |
| Frontend | HTML5, CSS3, JavaScript |
| Translation Engine | `deep-translator` (Google Translate) |
| Icons | Font Awesome 6 |
| Fonts | Inter (Google Fonts) |

---

## 📋 Prerequisites

- Python 3.6+
- Internet connection (required for translations)

---

## 🚀 Installation & Setup

**1. Clone the repository:**
```bash
git clone <repository-url>
cd "Language translator"
```

**2. Install Python dependencies:**
```bash
pip install -r requirements.txt
```

**3. Run the application:**
```bash
python app.py
```

**4. Open in your browser:**
```
http://127.0.0.1:5000
```

---

## 🗂️ Project Structure

```
├── app.py                    # Flask backend — routes and translation logic
├── templates/
│   └── index.html            # Main HTML page
├── static/
│   └── style.css             # Custom CSS styles
├── requirements.txt          # Python dependencies
│
├── check_packages.py         # Utility: lists installed/available Argos packages
├── list_all_packages.py      # Utility: lists all available Argos translation packages
├── setup_models.py           # Utility: downloads Argos offline translation models
├── verify_deep_translator.py # Utility: tests deep-translator (online) translations
└── verify_new_langs.py       # Utility: tests Argos (offline) translations
```

> **Note:** The `check_packages.py`, `setup_models.py`, and `verify_*.py` scripts are developer utilities for testing and managing offline translation packages (Argos Translate). They are not required to run the main app.

---

## 🔧 How It Works

1. The user enters text and selects a source and target language in the browser.
2. On clicking **"Translate Now"**, the frontend sends a `POST` request to the `/translate` Flask endpoint with the text and language codes.
3. Flask passes the request to `GoogleTranslator` from the `deep-translator` library.
4. The translated result is returned as JSON and displayed in the output box.

---

## 🌍 Supported Languages

| Language | Code |
|----------|------|
| English  | `en` |
| Hindi    | `hi` |
| Marathi  | `mr` |
| French   | `fr` |
| Spanish  | `es` |
| Japanese | `ja` |
| German   | `de` |

---

## ⚠️ Notes

- Translations require an active internet connection since they rely on Google Translate.
- The app runs in Flask's debug mode by default (`debug=True`). For production use, disable debug mode and deploy with a production WSGI server like **Gunicorn**.

---

## 📦 Dependencies

```
flask
requests
deep-translator
```

Install all at once:
```bash
pip install -r requirements.txt
```
