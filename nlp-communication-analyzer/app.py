"""NLP Communication Analyzer & Responder - Main Streamlit Application"""

import streamlit as st
import logging
from datetime import datetime

from backend.pipeline import NLPAnalyzer
from frontend.dashboard import render_sidebar, render_results, render_response, render_chat_history
from frontend.charts import create_analytics_dashboard
from frontend.styles import get_css

logging.basicConfig(level=logging.WARNING)
logger = logging.getLogger(__name__)

st.set_page_config(
    page_title="NLP Communication Analyzer",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

def init_session_state():
    """Initialize session state variables."""
    if 'analyzer' not in st.session_state:
        st.session_state['analyzer'] = NLPAnalyzer()
    if 'messages' not in st.session_state:
        st.session_state['messages'] = []
    if 'dark_mode' not in st.session_state:
        st.session_state['dark_mode'] = True
    if 'show_analytics' not in st.session_state:
        st.session_state['show_analytics'] = False
    if 'voice_input_enabled' not in st.session_state:
        st.session_state['voice_input_enabled'] = False

def main():
    """Main application entry point."""
    init_session_state()
    
    dark_mode = render_sidebar()
    
    st.markdown(get_css(dark_mode), unsafe_allow_html=True)
    
    st.markdown('<h1 class="main-header">🧠 NLP Communication Analyzer</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; color: #666;">AI-powered multilingual analysis with sentiment, emotion, intent & sarcasm detection</p>', unsafe_allow_html=True)
    
    st.divider()
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        user_input = st.text_area(
            "Enter text to analyze:",
            placeholder="Type or paste your text here...",
            height=120,
            label_visibility="collapsed"
        )
    
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        analyze_button = st.button("🔍 Analyze", type="primary", use_container_width=True)
        
        if st.session_state['voice_input_enabled']:
            voice_button = st.button("🎤 Voice Input", use_container_width=True)
    
    if st.button("📊 Analytics Dashboard", use_container_width=True):
        st.session_state['show_analytics'] = not st.session_state['show_analytics']
    
    if analyze_button and user_input.strip():
        with st.spinner("Analyzing..."):
            try:
                analysis = st.session_state['analyzer'].analyze(user_input)
                
                st.session_state['messages'].append({
                    'role': 'user',
                    'content': user_input,
                    'timestamp': datetime.now().isoformat()
                })
                
                response_text = analysis.get('response', {}).get('response', '')
                st.session_state['messages'].append({
                    'role': 'assistant',
                    'content': response_text,
                    'analysis': analysis,
                    'timestamp': datetime.now().isoformat()
                })
                
                st.rerun()
                
            except Exception as e:
                st.error(f"Analysis failed: {e}")
                logger.error(f"Analysis error: {e}")
    
    if st.session_state['show_analytics']:
        st.divider()
        st.markdown("## 📊 Analytics Dashboard")
        
        stats = st.session_state['analyzer'].get_stats()
        history = st.session_state['analyzer'].get_history()
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Analyses", stats['total_analyses'])
        with col2:
            st.metric("Avg Confidence", f"{stats['average_confidence']:.1f}%")
        with col3:
            st.metric("Positive", stats['positive_count'], delta=f"{stats.get('positive_ratio', 0)*100:.1f}%")
        with col4:
            st.metric("Negative", stats['negative_count'], delta=f"{stats.get('negative_ratio', 0)*100:.1f}%")
        
        if history:
            charts = create_analytics_dashboard(stats, history)
            
            col1, col2 = st.columns(2)
            with col1:
                st.plotly_chart(charts['sentiment_pie'], use_container_width=True)
            with col2:
                st.plotly_chart(charts['confidence_line'], use_container_width=True)
            
            col1, col2 = st.columns(2)
            with col1:
                st.plotly_chart(charts['language_bar'], use_container_width=True)
            with col2:
                st.plotly_chart(charts['intent_pie'], use_container_width=True)
    
    if st.session_state['messages']:
        st.divider()
        render_chat_history()
        
        if st.session_state['messages']:
            last_analysis = st.session_state['messages'][-1].get('analysis')
            if last_analysis:
                st.divider()
                st.markdown("## 📋 Last Analysis Details")
                render_results(last_analysis)
                render_response(last_analysis.get('response'))
    
    st.divider()
    st.markdown("""
    <footer>
        <p>Built with 🤖 Transformers + Streamlit | NLP Communication Analyzer v1.0</p>
        <p style="font-size: 0.75rem; color: #999;">Supports 20+ languages | Real-time analysis</p>
    </footer>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()