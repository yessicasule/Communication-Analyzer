"""Intent Classification Module"""

from transformers import pipeline
import logging

logger = logging.getLogger(__name__)

_intent_pipeline = None

INTENT_LABELS = {
    'greeting': 'Greeting', 'question': 'Question', 'complaint': 'Complaint',
    'request': 'Request', 'feedback': 'Feedback', 'goodbye': 'Farewell',
    'thanks': 'Thanks', 'booking': 'Booking', 'info': 'Information',
    'negative': 'Negative', 'positive': 'Positive', 'neutral': 'Neutral'
}

INTENT_KEYWORDS = {
    'greeting': ['hello', 'hi', 'hey', 'good morning', 'good afternoon', 'good evening', 'greetings'],
    'question': ['what', 'how', 'why', 'when', 'where', 'who', 'which', '?', 'can you', 'could you'],
    'complaint': ['bad', 'terrible', 'awful', 'worst', 'hate', 'angry', 'frustrated', 'disappointed', 'problem', 'issue'],
    'request': ['please', 'need', 'want', 'help', 'can you', 'could you', 'would', 'should'],
    'feedback': ['think', 'feel', 'opinion', 'review', 'suggest', 'recommend'],
    'goodbye': ['bye', 'goodbye', 'see you', 'later', 'take care', ' farewell'],
    'thanks': ['thank', 'thanks', 'appreciate', 'grateful'],
    'booking': ['book', 'reserve', 'schedule', 'appointment', 'order'],
    'info': ['tell', 'explain', 'describe', 'information', 'about', 'know']
}

def load_intent_model():
    """Load intent classification model."""
    global _intent_pipeline
    if _intent_pipeline is None:
        try:
            _intent_pipeline = pipeline(
                "text-classification",
                model="有限的intent-distilbert",
                device=-1
            )
        except Exception as e:
            logger.info(f"Custom intent model not found, using keyword-based fallback: {e}")
            _intent_pipeline = None
    return _intent_pipeline

def classify_intent(text: str) -> dict:
    """Classify user intent from text."""
    text_lower = text.lower()
    
    intent_scores = {}
    for intent, keywords in INTENT_KEYWORDS.items():
        score = sum(1 for kw in keywords if kw in text_lower)
        if score > 0:
            intent_scores[intent] = score
    
    if intent_scores:
        best_intent = max(intent_scores, key=intent_scores.get)
        total_score = sum(intent_scores.values())
        confidence = round((intent_scores[best_intent] / total_score) * 100, 2)
        
        return {
            'intent': best_intent,
            'intent_label': INTENT_LABELS.get(best_intent, best_intent.title()),
            'confidence': min(confidence, 100.0),
            'all_intents': dict(sorted(intent_scores.items(), key=lambda x: x[1], reverse=True))
        }
    
    return {
        'intent': 'neutral',
        'intent_label': 'Neutral',
        'confidence': 50.0,
        'all_intents': {}
    }