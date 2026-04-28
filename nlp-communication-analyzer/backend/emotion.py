"""Emotion Detection Module"""

from transformers import pipeline
import logging

logger = logging.getLogger(__name__)

_emotion_pipeline = None

EMOTION_LABELS = {
    'joy': 'Happy', 'happy': 'Happy', 'love': 'Loving', 'anger': 'Angry',
    'sadness': 'Sad', 'sad': 'Sad', 'fear': 'Fearful', 'surprise': 'Surprised',
    'neutral': 'Neutral', 'trust': 'Trusting', 'disgust': 'Disgusted'
}

def load_emotion_model():
    """Load emotion detection model."""
    global _emotion_pipeline
    if _emotion_pipeline is None:
        try:
            _emotion_pipeline = pipeline(
                "text-classification",
                model="j-hartmann/emotion-english-distilroberta-base",
                top_k=None,
                device=-1
            )
        except Exception as e:
            logger.warning(f"Primary emotion model failed, trying fallback: {e}")
            try:
                _emotion_pipeline = pipeline(
                    "text-classification",
                    model="bhadresh-savani/distilbert-base-uncased-emotion",
                    top_k=None,
                    device=-1
                )
            except Exception as e2:
                logger.error(f"Fallback emotion model also failed: {e2}")
                _emotion_pipeline = None
    return _emotion_pipeline

def detect_emotion(text: str) -> dict:
    """Detect emotion in text."""
    model = load_emotion_model()
    if model is None:
        return {'emotion': 'neutral', 'emotion_label': 'Neutral', 'confidence': 50.0}
    
    try:
        result = model(text[:512])[0]
        if isinstance(result, list) and len(result) > 0:
            top_emotion = result[0]
            emotion = top_emotion['label'].lower()
            
            return {
                'emotion': emotion,
                'emotion_label': EMOTION_LABELS.get(emotion, top_emotion['label']),
                'confidence': round(top_emotion['score'] * 100, 2),
                'all_emotions': [{'emotion': r['label'], 'score': round(r['score'], 4)} for r in result[:5]]
            }
        return {'emotion': 'neutral', 'emotion_label': 'Neutral', 'confidence': 50.0}
    except Exception as e:
        logger.error(f"Emotion detection error: {e}")
        return {'emotion': 'neutral', 'emotion_label': 'Neutral', 'confidence': 50.0}