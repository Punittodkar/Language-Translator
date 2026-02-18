from flask import Flask, render_template, request, jsonify
from deep_translator import GoogleTranslator

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/translate", methods=["POST"])
def translate_text():
    data = request.json
    text = data.get("text", "").strip()
    source = data.get("source")
    target = data.get("target")

    if not text:
        return jsonify({"translatedText": "Please enter text."})

    try:
        # Use GoogleTranslator
        translator = GoogleTranslator(source=source, target=target)
        result = translator.translate(text)
        return jsonify({"translatedText": result})

    except Exception as e:
        print(f"Translation Error: {e}")
        return jsonify({
            "translatedText": "Error: Could not translate. Check internet connection."
        })

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
