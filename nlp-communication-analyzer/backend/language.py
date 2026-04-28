"""Language Detection and Translation Module"""

from langdetect import detect, LangDetectException
from deep_translator import GoogleTranslator
import logging

logger = logging.getLogger(__name__)

SUPPORTED_LANGUAGES = {
    'en': 'English', 'es': 'Spanish', 'fr': 'French', 'de': 'German',
    'it': 'Italian', 'pt': 'Portuguese', 'ru': 'Russian', 'zh-cn': 'Chinese',
    'ja': 'Japanese', 'ko': 'Korean', 'ar': 'Arabic', 'hi': 'Hindi',
    'nl': 'Dutch', 'pl': 'Polish', 'tr': 'Turkish', 'vi': 'Vietnamese',
    'th': 'Thai', 'id': 'Indonesian', 'uk': 'Ukrainian', 'cs': 'Czech'
}

def detect_language(text: str) -> dict:
    """Detect the language of input text."""
    try:
        lang_code = detect(text)
        return {
            'language_code': lang_code,
            'language_name': SUPPORTED_LANGUAGES.get(lang_code, lang_code),
            'is_english': lang_code == 'en'
        }
    except LangDetectException:
        return {'language_code': 'unknown', 'language_name': 'Unknown', 'is_english': False}

def translate_to_english(text: str, source_lang: str = 'auto') -> dict:
    """Translate text to English."""
    try:
        translator = GoogleTranslator(source=source_lang, target='en')
        translated = translator.translate(text)
        return {'translated_text': translated, 'success': True}
    except Exception as e:
        logger.error(f"Translation error: {e}")
        return {'translated_text': text, 'success': False, 'error': str(e)}

def translate_from_english(text: str, target_lang: str) -> dict:
    """Translate text from English to target language."""
    try:
        translator = GoogleTranslator(source='en', target=target_lang)
        translated = translator.translate(text)
        return {'translated_text': translated, 'success': True}
    except Exception as e:
        logger.error(f"Translation error: {e}")
        return {'translated_text': text, 'success': False, 'error': str(e)}

def get_supported_languages() -> dict:
    """Return dictionary of supported languages."""
    return SUPPORTED_LANGUAGES