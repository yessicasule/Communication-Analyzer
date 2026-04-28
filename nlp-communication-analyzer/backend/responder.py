"""Response Generation Module"""

import random
import logging

logger = logging.getLogger(__name__)

RESPONSE_TEMPLATES = {
    'greeting': [
        "Hello! How can I assist you today?",
        "Hi there! What brings you here today?",
        "Welcome! I'm here to help. What can I do for you?",
        "Good to see you! How may I help you?"
    ],
    'positive': [
        "That's wonderful to hear!",
        "Great to know you're feeling positive!",
        "I'm glad things are going well!",
        "That's fantastic! How can I help maintain this positive energy?"
    ],
    'negative': [
        "I'm sorry you're having a difficult time. Let me help.",
        "I understand this is frustrating. How can I assist?",
        "I'm here to help you through this. What's the issue?",
        "Let's work together to resolve this."
    ],
    'sad': [
        "I'm here for you. Would you like to talk about it?",
        "I sense you might be feeling down. I'm available to listen.",
        "I'm sorry you're feeling this way. How can I help?"
    ],
    'angry': [
        "I understand your frustration. Let's address this together.",
        "I can see you're upset. I'll do my best to help.",
        "Your concerns are important. Let me help resolve this."
    ],
    'question': [
        "Great question! Let me provide some insight.",
        "That's an interesting query. Here's what I think...",
        "I'd be happy to help with that.",
        "Let me break this down for you."
    ],
    'thanks': [
        "You're welcome! Is there anything else I can help with?",
        "Happy to help! Feel free to ask if you need more.",
        "My pleasure! Let me know if there's anything else."
    ],
    'goodbye': [
        "Take care! Hope to see you again soon.",
        "Goodbye! Have a wonderful day!",
        "See you later! Best wishes!",
        "Bye for now! Don't hesitate to return if you need help."
    ],
    'complaint': [
        "I apologize for any inconvenience. Let me help resolve this.",
        "Thank you for bringing this to my attention. How can I fix it?",
        "I understand your frustration and want to help. Please share more details."
    ],
    'sarcastic': [
        "Ah, the sarcasm! I appreciate the humor. Let's get to the real issue.",
        "Interesting choice of words! What would you really like help with?",
        "I detect some sarcasm, but I'm here for whatever you need!"
    ],
    'neutral': [
        "I understand. How can I help you further?",
        "Got it. Let me know if there's anything specific you need.",
        "Noted. What would you like to explore?",
        "I'm here to help. What's on your mind?"
    ]
}

CONTEXTUAL_ADDITIONS = {
    'high_confidence': " I'm quite certain about this.",
    'low_confidence': " Though I might need more context to be sure.",
    'action_needed': " Would you like me to suggest some next steps?"
}

def generate_response(text: str, analysis: dict) -> dict:
    """Generate smart contextual response based on analysis."""
    try:
        intent = analysis.get('intent', 'neutral')
        sentiment = analysis.get('sentiment_category', 'neutral')
        emotion = analysis.get('emotion', 'neutral')
        is_sarcastic = analysis.get('is_sarcastic', False)
        confidence = analysis.get('confidence', 50.0)
        
        if is_sarcastic:
            response_type = 'sarcastic'
        elif sentiment in ['positive', 'negative']:
            response_type = sentiment
        elif emotion in ['sad', 'angry', 'happy', 'fear']:
            response_type = emotion
        elif intent in RESPONSE_TEMPLATES:
            response_type = intent
        else:
            response_type = 'neutral'
        
        base_response = random.choice(RESPONSE_TEMPLATES.get(response_type, RESPONSE_TEMPLATES['neutral']))
        
        contextual_addition = ''
        if confidence > 80:
            contextual_addition = CONTEXTUAL_ADDITIONS['high_confidence']
        elif confidence < 40:
            contextual_addition = CONTEXTUAL_ADDITIONS['low_confidence']
        
        if intent in ['request', 'question']:
            contextual_addition += CONTEXTUAL_ADDITIONS['action_needed']
        
        final_response = base_response + contextual_addition
        
        return {
            'response': final_response,
            'response_type': response_type,
            'contextual': bool(contextual_addition),
            'language': analysis.get('original_language', 'en')
        }
    except Exception as e:
        logger.error(f"Response generation error: {e}")
        return {
            'response': "I'm here to help. How can I assist you?",
            'response_type': 'fallback',
            'contextual': False
        }