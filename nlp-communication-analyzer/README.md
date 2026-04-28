# NLP Communication Analyzer

AI-powered multilingual chatbot that detects:

- **Sentiment** - Positive, Negative, Neutral analysis
- **Emotion** - Joy, Anger, Sadness, Fear, Love, Surprise
- **Intent** - Greetings, Questions, Complaints, Requests
- **Sarcasm** - Detection with confidence scoring
- **Language** - Support for 20+ languages

and generates context-aware intelligent responses.

## Tech Stack

- **Python 3.8+** - Core language
- **Transformers** - HuggingFace models for NLP
- **PyTorch** - Deep learning framework
- **Streamlit** - Web UI framework
- **Langdetect** - Language detection
- **Deep Translator** - Multilingual translation
- **Plotly** - Interactive charts

## Features

- Real-time NLP analysis
- Multilingual support (20+ languages)
- Interactive analytics dashboard
- Chat history with export
- Dark/Light mode toggle
- Sentiment, Emotion, Intent, Sarcasm detection
- Contextual response generation
- Processing time tracking

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/nlp-communication-analyzer.git
cd nlp-communication-analyzer

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Run the application
streamlit run app.py
```

## Project Structure

```
nlp-communication-analyzer/
├── backend/           # Core NLP modules
│   ├── language.py   # Language detection & translation
│   ├── sentiment.py  # Sentiment analysis
│   ├── emotion.py    # Emotion detection
│   ├── intent.py     # Intent classification
│   ├── sarcasm.py    # Sarcasm detection
│   ├── responder.py  # Response generation
│   └── pipeline.py   # Main orchestration
├── frontend/         # UI components
│   ├── dashboard.py  # Streamlit dashboard
│   ├── charts.py     # Visualization
│   └── styles.py     # Custom CSS
├── data/            # Sample datasets
├── tests/           # Unit tests
├── docs/            # Documentation
├── app.py           # Main application
└── requirements.txt # Dependencies
```

## Usage

1. Enter text in the input box
2. Click "Analyze" to process
3. View detailed analysis results
4. Toggle analytics dashboard for statistics
5. Export chat history as CSV

## API Usage

```python
from backend.pipeline import NLPAnalyzer

analyzer = NLPAnalyzer()
result = analyzer.analyze("I love this product! It's amazing.")

print(result['sentiment'])  # {'label': 'POSITIVE', 'score': 0.99, ...}
print(result['emotion'])    # {'emotion': 'joy', 'confidence': 85.2, ...}
print(result['intent'])     # {'intent': 'feedback', 'confidence': 75.0, ...}
print(result['response'])   # Smart contextual response
```

## Testing

```bash
pytest tests/ -v
```

## License

MIT License - See LICENSE file for details.