import argostranslate.translate
import argostranslate.package

def test_translation(text, from_code, to_code):
    try:
        translatedText = argostranslate.translate.translate(text, from_code, to_code)
        print(f"{from_code}->{to_code}: {text} -> {translatedText}")
    except Exception as e:
        print(f"Error translating {from_code}->{to_code}: {e}")

# Test new languages

test_translation("Hello world", "en", "ja")
test_translation("Hello world", "en", "fr")
test_translation("Hello world", "en", "es")
