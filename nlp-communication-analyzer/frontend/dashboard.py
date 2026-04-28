"""Streamlit Dashboard Module"""

import streamlit as st
import pandas as pd
from datetime import datetime
import json

def render_sidebar():
    """Render sidebar settings."""
    st.sidebar.title("Settings")
    
    dark_mode = st.sidebar.toggle("Dark Mode", value=True)
    
    st.session_state['dark_mode'] = dark_mode
    
    st.sidebar.divider()
    
    st.sidebar.subheader("Session Info")
    if 'analyzer' in st.session_state:
        stats = st.session_state['analyzer'].get_stats()
        st.sidebar.metric("Total Analyses", stats['total_analyses'])
        st.sidebar.metric("Avg Confidence", f"{stats['average_confidence']:.1f}%")
    
    st.sidebar.divider()
    
    if st.sidebar.button("Export History (CSV)"):
        export_history()
    
    if st.sidebar.button("Clear History"):
        clear_history()
    
    return dark_mode

def render_results(analysis: dict):
    """Render analysis results in a structured format."""
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Language")
        lang = analysis.get('language', {})
        st.write(f"**Detected:** {lang.get('language_name', 'Unknown')}")
        st.write(f"**Code:** `{lang.get('language_code', 'N/A')}`")
        
        if not lang.get('is_english', True):
            trans = analysis.get('translation', {})
            if trans.get('success'):
                st.write(f"**Translated:** {trans.get('translated_text', '')[:100]}...")
    
    with col2:
        st.markdown("### Sentiment")
        sent = analysis.get('sentiment', {})
        emoji = "🟢" if sent.get('category') == 'positive' else "🔴" if sent.get('category') == 'negative' else "⚪"
        st.write(f"{emoji} **{sent.get('label', 'NEUTRAL')}**")
        st.progress(sent.get('score', 0.5))
        st.caption(f"Confidence: {sent.get('confidence', 0):.1f}%")
    
    col3, col4 = st.columns(2)
    
    with col3:
        st.markdown("### Emotion")
        emot = analysis.get('emotion', {})
        st.write(f"**{emot.get('emotion_label', 'Neutral')}**")
        st.caption(f"Confidence: {emot.get('confidence', 0):.1f}%")
        
        if 'all_emotions' in emot:
            with st.expander("All Emotions"):
                for e in emot['all_emotions'][:5]:
                    st.write(f"  {e['emotion']}: {e['score']:.2f}")
    
    with col4:
        st.markdown("### Intent")
        intent = analysis.get('intent', {})
        st.write(f"**{intent.get('intent_label', 'Neutral')}**")
        st.caption(f"Confidence: {intent.get('confidence', 0):.1f}%")
    
    col5, col6 = st.columns(2)
    
    with col5:
        st.markdown("### Sarcasm")
        sarc = analysis.get('sarcasm', {})
        sarc_emoji = "🤔" if sarc.get('is_sarcastic') else "✅"
        st.write(f"{sarc_emoji} **{'Detected' if sarc.get('is_sarcastic') else 'Not Detected'}**")
        st.caption(f"Level: {sarc.get('sarcasm_level', 'low')}")
    
    with col6:
        st.markdown("### Processing")
        st.write(f"Time: {analysis.get('processing_time_ms', 0):.1f} ms")
        st.caption(f"Confidence: {analysis.get('confidence', 0):.1f}%")

def render_response(response_data: dict):
    """Render AI response."""
    if not response_data:
        return
    
    st.markdown("### AI Response")
    st.success(response_data.get('response', 'No response generated'))
    
    with st.expander("Response Details"):
        st.write(f"Type: {response_data.get('response_type', 'unknown')}")
        st.write(f"Contextual: {'Yes' if response_data.get('contextual') else 'No'}")

def render_chat_history():
    """Render chat history."""
    if 'messages' not in st.session_state or not st.session_state['messages']:
        return
    
    st.markdown("### Chat History")
    
    for i, msg in enumerate(st.session_state['messages']):
        with st.chat_message(msg['role']):
            st.markdown(msg['content'])
            if 'analysis' in msg:
                with st.expander("Analysis Details"):
                    render_results(msg['analysis'])

def export_history():
    """Export analysis history to CSV."""
    if 'analyzer' in st.session_state:
        try:
            filename = f"nlp_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
            st.session_state['analyzer'].export_history(filename)
            st.sidebar.success(f"Exported to {filename}")
        except Exception as e:
            st.sidebar.error(f"Export failed: {e}")

def clear_history():
    """Clear analysis history."""
    st.session_state['messages'] = []
    if 'analyzer' in st.session_state:
        st.session_state['analyzer'].analysis_history = []
    st.rerun()

def apply_custom_css(dark_mode: bool = True):
    """Apply custom CSS styling."""
    if dark_mode:
        st.markdown("""
        <style>
        .stApp { background-color: #0e1117; }
        .main-header { color: #ffffff; text-align: center; padding: 1rem; }
        .metric-card { background: #1e2128; padding: 1rem; border-radius: 0.5rem; }
        </style>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <style>
        .stApp { background-color: #ffffff; }
        .main-header { color: #000000; text-align: center; padding: 1rem; }
        .metric-card { background: #f0f2f6; padding: 1rem; border-radius: 0.5rem; }
        </style>
        """, unsafe_allow_html=True)