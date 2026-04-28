"""Sarcasm Detection Module"""

from transformers import pipeline
import logging
import re

logger = logging.getLogger(__name__)

_sarcasm_pipeline = None

SARCASM_INDICATORS = [
    r'\bsure\b', r'\kyeah right\b', r'\bwow\b', r'\breally\b', r'\bobviously\b',
    r'\bclearly\b', r'\bdefinitely\b', r'\bof course\b', r'\bnot\b', r'\bwhatever\b',
    r'\bplease\b', r'\bkill me\b', r'\bmy bad\b', r'\bthanks a lot\b', r'\bjust great\b',
    r'\bperfect\b', r'\bfantastic\b', r'\bamazing\b', r'\btoo bad\b', r'\bbig surprise\b'
]

def load_sarcasm_model():
    """Load sarcasm detection model."""
    global _sarcasm_pipeline
    if _sarcasm_pipeline is None:
        try:
            _sarcasm_pipeline = pipeline(
                "text-classification",
                model="m-chairge/sarcasm_detector",
                device=-1
            )
        except Exception as e:
            logger.warning(f"Sarcasm model not available, using keyword-based detection: {e}")
            _sarcasm_pipeline = None
    return _sarcasm_pipeline

def detect_sarcasm(text: str) -> dict:
    """Detect sarcasm in text."""
    model = load_sarcasm_model()
    
    try:
        if model is not None:
            result = model(text[:512])[0]
            is_sarcastic = result['label'] == 'SARCASM' or result['score'] > 0.6
            return {
                'is_sarcastic': is_sarcastic,
                'confidence': round(result['score'] * 100, 2),
                'sarcasm_level': 'high' if result['score'] > 0.7 else 'medium' if result['score'] > 0.5 else 'low'
            }
    except Exception as e:
        logger.warning(f"Model-based sarcasm detection failed: {e}")
    
    text_lower = text.lower()
    indicator_count = sum(1 for pattern in SARCASM_INDICATORS if re.search(pattern, text_lower, re.IGNORECASE))
    
    sarcasm_score = min(indicator_count * 0.2, 1.0)
    
    has_obvious_negation = 'not' in text_lower or "n't" in text_lower
    has_intensifiers = any(w in text_lower for w in ['really', 'so', 'very', 'totally', 'absolutely'])
    
    if has_obvious_negation and has_intensifiers:
        sarcasm_score = min(sarcasm_score + 0.3, 1.0)
    
    is_sarcastic = sarcasm_score > 0.3
    
    return {
        'is_sarcastic': is_sarcastic,
        'confidence': round(sarcasm_score * 100, 2),
        'sarcasm_level': 'high' if sarcasm_score > 0.6 else 'medium' if sarcasm_score > 0.3 else 'low',
        'indicator_count': indicator_count
    }