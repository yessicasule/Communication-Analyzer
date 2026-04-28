"""Backend package initialization"""

from .language import detect_language, translate_to_english, translate_from_english
from .sentiment import analyze_sentiment, load_sentiment_model
from .emotion import detect_emotion, load_emotion_model
from .intent import classify_intent, load_intent_model
from .sarcasm import detect_sarcasm, load_sarcasm_model
from .responder import generate_response
from .pipeline import NLPAnalyzer, run_nlp_pipeline

__all__ = [
    'detect_language', 'translate_to_english', 'translate_from_english',
    'analyze_sentiment', 'load_sentiment_model',
    'detect_emotion', 'load_emotion_model',
    'classify_intent', 'load_intent_model',
    'detect_sarcasm', 'load_sarcasm_model',
    'generate_response',
    'NLPAnalyzer', 'run_nlp_pipeline'
]