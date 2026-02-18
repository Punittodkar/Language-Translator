from deep_translator import GoogleTranslator

def test_translation(text, source, target):
    try:
        translator = GoogleTranslator(source=source, target=target)
        result = translator.translate(text)
        print(f"{source}->{target}: {text} -> {result}")
    except Exception as e:
        print(f"Error {source}->{target}: {e}")

# Test with Marathi and others
test_translation("Hello world", "en", "mr")
test_translation("Namaste", "hi", "en")
test_translation("Bonjour", "fr", "en")
