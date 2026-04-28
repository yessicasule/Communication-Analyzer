"""Test suite for NLP Pipeline"""

import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.pipeline import NLPAnalyzer, run_nlp_pipeline
from backend.sentiment import analyze_sentiment
from backend.emotion import detect_emotion
from backend.intent import classify_intent
from backend.language import detect_language

class TestSentiment:
    """Tests for sentiment analysis."""
    
    def test_positive_sentiment(self):
        result = analyze_sentiment("I love this product! It's amazing!")
        assert result['category'] in ['positive', 'negative', 'neutral']
        assert 'score' in result
    
    def test_negative_sentiment(self):
        result = analyze_sentiment("This is terrible and I hate it.")
        assert result['category'] in ['positive', 'negative', 'neutral']
        assert 'score' in result
    
    def test_empty_text(self):
        result = analyze_sentiment("")
        assert result['category'] == 'neutral'

class TestEmotion:
    """Tests for emotion detection."""
    
    def test_emotion_detection(self):
        result = detect_emotion("I'm so happy today!")
        assert 'emotion' in result
        assert 'confidence' in result
    
    def test_neutral_emotion(self):
        result = detect_emotion("The meeting is at 3pm.")
        assert 'emotion' in result

class TestIntent:
    """Tests for intent classification."""
    
    def test_greeting_intent(self):
        result = classify_intent("Hello, how are you?")
        assert result['intent'] in ['greeting', 'neutral']
    
    def test_question_intent(self):
        result = classify_intent("What is the weather like?")
        assert result['intent'] in ['question', 'neutral']

class TestLanguage:
    """Tests for language detection."""
    
    def test_english_detection(self):
        result = detect_language("Hello, how are you today?")
        assert result['language_code'] == 'en'
        assert result['is_english'] == True
    
    def test_spanish_detection(self):
        result = detect_language("Hola, como estas hoy?")
        assert 'language_code' in result
    
    def test_chinese_detection(self):
        result = detect_language("今天天气真好")
        assert 'language_code' in result

class TestPipeline:
    """Tests for main NLP pipeline."""
    
    def test_full_analysis(self):
        result = run_nlp_pipeline("I love this! It's wonderful.", include_response=True)
        assert 'sentiment' in result
        assert 'emotion' in result
        assert 'intent' in result
        assert 'response' in result
    
    def test_multilingual_analysis(self):
        result = run_nlp_pipeline("Bonjour, comment allez-vous?", include_response=True)
        assert 'language' in result
        assert 'translation' in result
    
    def test_empty_input(self):
        result = run_nlp_pipeline("")
        assert 'error' in result
    
    def test_stats_tracking(self):
        analyzer = NLPAnalyzer()
        analyzer.analyze("This is great!")
        analyzer.analyze("This is terrible!")
        stats = analyzer.get_stats()
        assert stats['total_analyses'] == 2
        assert stats['positive_count'] + stats['negative_count'] == 2

class TestHistory:
    """Tests for analysis history."""
    
    def test_history_recording(self):
        analyzer = NLPAnalyzer()
        analyzer.analyze("First message")
        analyzer.analyze("Second message")
        history = analyzer.get_history()
        assert len(history) == 2
    
    def test_history_limit(self):
        analyzer = NLPAnalyzer()
        for i in range(5):
            analyzer.analyze(f"Message {i}")
        history = analyzer.get_history(limit=2)
        assert len(history) == 2

if __name__ == "__main__":
    pytest.main([__file__, "-v"])