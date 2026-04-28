AGENTS.md

# AI Agent Instructions for NLP Communication Analyzer

## Project Overview
AI-powered multilingual chatbot with sentiment, emotion, intent, sarcasm detection and response generation.

## Commands

### Run the Application
```bash
cd nlp-communication-analyzer
pip install -r requirements.txt
streamlit run app.py
```

### Run Tests
```bash
cd nlp-communication-analyzer
pytest tests/ -v
```

### Project Structure
- `backend/` - Core NLP modules (language, sentiment, emotion, intent, sarcasm, responder, pipeline)
- `frontend/` - UI components (dashboard, charts, styles)
- `data/datasets/` - Training/testing datasets
- `tests/` - Unit tests with pytest

## Key Files
- `app.py` - Main Streamlit application
- `backend/pipeline.py` - Main NLP orchestration
- `requirements.txt` - Dependencies