"""Sentiment Analysis Module"""

from transformers import pipeline
import logging

logger = logging.getLogger(__name__)

_sentiment_pipeline = None

def load_sentiment_model():
    """Load sentiment analysis model."""
    global _sentiment_pipeline
    if _sentiment_pipeline is None:
        try:
            _sentiment_pipeline = pipeline(
                "sentiment-analysis",
                model="distilbert-base-uncased-finetuned-sst-2-english",
                device=-1
            )
        except Exception as e:
            logger.error(f"Failed to load sentiment model: {e}")
            _sentiment_pipeline = None
    return _sentiment_pipeline

def analyze_sentiment(text: str) -> dict:
    """Analyze sentiment of text."""
    model = load_sentiment_model()
    if model is None:
        return {'label': 'NEUTRAL', 'score': 0.5, 'category': 'neutral'}
    
    try:
        result = model(text[:512])[0]
        label = result['label']
        score = result['score']
        
        category = 'positive' if label == 'POSITIVE' else 'negative' if label == 'NEGATIVE' else 'neutral'
        
        return {
            'label': label,
            'score': round(score, 4),
            'category': category,
            'confidence': round(score * 100, 2)
        }
    except Exception as e:
        logger.error(f"Sentiment analysis error: {e}")
        return {'label': 'NEUTRAL', 'score': 0.5, 'category': 'neutral', 'error': str(e)}