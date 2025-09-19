from googletrans import Translator

translator = Translator()

def translate_text(text: str, dest_lang: str = "en") -> str:
    return translator.translate(text, dest=dest_lang).text
