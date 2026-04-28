"""Main NLP Pipeline Module - Orchestrates all NLP components"""

import logging
from datetime import datetime
from typing import Dict, Any, Optional

from .language import detect_language, translate_to_english, translate_from_english
from .sentiment import analyze_sentiment
from .emotion import detect_emotion
from .intent import classify_intent
from .sarcasm import detect_sarcasm
from .responder import generate_response

logger = logging.getLogger(__name__)

class NLPAnalyzer:
    """Main NLP analyzer that orchestrates all components."""
    
    def __init__(self):
        self.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.analysis_history = []
        self.stats = {
            'total_analyses': 0,
            'positive_count': 0,
            'negative_count': 0,
            'neutral_count': 0,
            'languages_detected': {},
            'common_intents': {},
            'average_confidence': 0
        }
    
    def analyze(self, text: str, include_response: bool = True) -> Dict[str, Any]:
        """Run full NLP analysis on input text."""
        if not text or not text.strip():
            return {'error': 'Empty text provided'}
        
        start_time = datetime.now()
        
        language_result = detect_language(text)
        original_lang = language_result['language_code']
        is_english = language_result['is_english']
        
        text_to_analyze = text
        if not is_english:
            translation_result = translate_to_english(text, original_lang)
            text_to_analyze = translation_result.get('translated_text', text)
        else:
            translation_result = {'translated_text': text, 'success': True}
        
        sentiment_result = analyze_sentiment(text_to_analyze)
        
        emotion_result = detect_emotion(text_to_analyze)
        
        intent_result = classify_intent(text_to_analyze)
        
        sarcasm_result = detect_sarcasm(text_to_analyze)
        
        analysis = {
            'timestamp': datetime.now().isoformat(),
            'original_text': text,
            'language': language_result,
            'translation': translation_result,
            'sentiment': sentiment_result,
            'sentiment_category': sentiment_result.get('category', 'neutral'),
            'emotion': emotion_result,
            'intent': intent_result,
            'is_sarcastic': sarcasm_result.get('is_sarcastic', False),
            'sarcasm': sarcasm_result,
            'confidence': sentiment_result.get('confidence', 50.0),
            'original_language': original_lang,
            'processing_time_ms': (datetime.now() - start_time).total_seconds() * 1000
        }
        
        if include_response:
            analysis['response'] = generate_response(text, analysis)
        
        self._update_stats(analysis)
        self.analysis_history.append(analysis)
        
        return analysis
    
    def _update_stats(self, analysis: Dict[str, Any]):
        """Update running statistics."""
        self.stats['total_analyses'] += 1
        
        sentiment = analysis.get('sentiment_category', 'neutral')
        if sentiment == 'positive':
            self.stats['positive_count'] += 1
        elif sentiment == 'negative':
            self.stats['negative_count'] += 1
        else:
            self.stats['neutral_count'] += 1
        
        lang = analysis.get('language', {}).get('language_code', 'unknown')
        self.stats['languages_detected'][lang] = self.stats['languages_detected'].get(lang, 0) + 1
        
        intent = analysis.get('intent', {}).get('intent', 'neutral')
        self.stats['common_intents'][intent] = self.stats['common_intents'].get(intent, 0) + 1
        
        total = self.stats['total_analyses']
        prev_avg = self.stats['average_confidence']
        new_conf = analysis.get('confidence', 50.0)
        self.stats['average_confidence'] = ((prev_avg * (total - 1)) + new_conf) / total
    
    def get_stats(self) -> Dict[str, Any]:
        """Get current session statistics."""
        return {
            **self.stats,
            'session_id': self.session_id,
            'positive_ratio': round(self.stats['positive_count'] / max(self.stats['total_analyses'], 1), 4),
            'negative_ratio': round(self.stats['negative_count'] / max(self.stats['total_analyses'], 1), 4),
            'neutral_ratio': round(self.stats['neutral_count'] / max(self.stats['total_analyses'], 1), 4)
        }
    
    def get_history(self, limit: Optional[int] = None) -> list:
        """Get analysis history."""
        if limit:
            return self.analysis_history[-limit:]
        return self.analysis_history
    
    def export_history(self, filepath: str):
        """Export analysis history to CSV."""
        import csv
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Timestamp', 'Original Text', 'Language', 'Sentiment', 'Emotion', 'Intent', 'Sarcasm', 'Confidence'])
            for entry in self.analysis_history:
                writer.writerow([
                    entry.get('timestamp', ''),
                    entry.get('original_text', ''),
                    entry.get('language', {}).get('language_name', ''),
                    entry.get('sentiment_category', ''),
                    entry.get('emotion', {}).get('emotion_label', ''),
                    entry.get('intent', {}).get('intent_label', ''),
                    'Yes' if entry.get('is_sarcastic') else 'No',
                    entry.get('confidence', 0)
                ])

def run_nlp_pipeline(text: str, include_response: bool = True) -> Dict[str, Any]:
    """Convenience function to run NLP pipeline."""
    analyzer = NLPAnalyzer()
    return analyzer.analyze(text, include_response)