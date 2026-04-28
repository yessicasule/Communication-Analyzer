"""Chart Visualization Module"""

import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

def create_sentiment_gauge(sentiment_score: float, label: str = "Sentiment") -> go.Figure:
    """Create a gauge chart for sentiment."""
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=sentiment_score * 100,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': label},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, 33], 'color': "#ff6b6b"},
                {'range': [33, 66], 'color': "#ffd93d"},
                {'range': [66, 100], 'color': "#6bcb77"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': sentiment_score * 100
            }
        }
    ))
    fig.update_layout(height=200, margin=dict(l=20, r=20, t=40, b=20))
    return fig

def create_emotion_bar_chart(emotions: list) -> go.Figure:
    """Create a bar chart for emotions."""
    if not emotions:
        return go.Figure()
    
    df = pd.DataFrame(emotions[:5])
    fig = px.bar(
        df, 
        x='emotion', 
        y='score', 
        title='Emotion Distribution',
        color='score',
        color_continuous_scale='Viridis'
    )
    fig.update_layout(
        height=250,
        showlegend=False,
        xaxis_title="Emotion",
        yaxis_title="Confidence"
    )
    return fig

def create_sentiment_pie_chart(positive: int, negative: int, neutral: int) -> go.Figure:
    """Create a pie chart for overall sentiment distribution."""
    fig = go.Figure(data=[go.Pie(
        labels=['Positive', 'Negative', 'Neutral'],
        values=[positive, negative, neutral],
        hole=0.4,
        marker=dict(colors=['#6bcb77', '#ff6b6b', '#ffd93d'])
    )])
    fig.update_layout(height=300, showlegend=True)
    return fig

def create_language_bar_chart(languages: dict) -> go.Figure:
    """Create a bar chart for language distribution."""
    if not languages:
        return go.Figure()
    
    df = pd.DataFrame(list(languages.items()), columns=['Language', 'Count'])
    fig = px.bar(df, x='Language', y='Count', title='Languages Detected', color='Count')
    fig.update_layout(height=250, showlegend=False)
    return fig

def create_intent_pie_chart(intents: dict) -> go.Figure:
    """Create a pie chart for intent distribution."""
    if not intents:
        return go.Figure()
    
    df = pd.DataFrame(list(intents.items()), columns=['Intent', 'Count'])
    fig = px.pie(df, values='Count', names='Intent', title='Intents Detected')
    fig.update_layout(height=300)
    return fig

def create_confidence_line_chart(history: list) -> go.Figure:
    """Create a line chart for confidence over time."""
    if not history:
        return go.Figure()
    
    df = pd.DataFrame([{
        'index': i,
        'confidence': h.get('confidence', 0),
        'sentiment': h.get('sentiment_category', 'neutral')
    } for i, h in enumerate(history)])
    
    fig = px.line(df, x='index', y='confidence', title='Confidence Over Time', markers=True)
    fig.update_layout(height=200, showlegend=False)
    return fig

def create_analytics_dashboard(stats: dict, history: list) -> dict:
    """Create all analytics charts for dashboard."""
    return {
        'sentiment_gauge': create_sentiment_gauge(
            stats.get('average_confidence', 50) / 100,
            "Average Analysis Confidence"
        ),
        'sentiment_pie': create_sentiment_pie_chart(
            stats.get('positive_count', 0),
            stats.get('negative_count', 0),
            stats.get('neutral_count', 0)
        ),
        'language_bar': create_language_bar_chart(stats.get('languages_detected', {})),
        'intent_pie': create_intent_pie_chart(stats.get('common_intents', {})),
        'confidence_line': create_confidence_line_chart(history)
    }