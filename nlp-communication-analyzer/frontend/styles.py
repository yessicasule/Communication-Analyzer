"""Custom Styles Module"""

CUSTOM_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    .main-header {
        font-family: 'Inter', sans-serif;
        font-size: 2.5rem;
        font-weight: 700;
        text-align: center;
        padding: 1.5rem 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .stTextInput > div > div > input {
        border-radius: 12px;
        border: 2px solid #e0e0e0;
        padding: 0.75rem 1rem;
        font-size: 1rem;
        transition: border-color 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.2);
    }
    
    .stButton > button {
        border-radius: 12px;
        padding: 0.5rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
    }
    
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 16px;
        padding: 1.5rem;
        color: white;
        text-align: center;
    }
    
    .metric-card h3 {
        margin: 0;
        font-size: 2rem;
        font-weight: 700;
    }
    
    .metric-card p {
        margin: 0.5rem 0 0;
        opacity: 0.9;
    }
    
    .result-card {
        background: white;
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
        margin: 1rem 0;
    }
    
    .chat-message {
        border-radius: 16px;
        padding: 1rem 1.5rem;
        margin: 0.5rem 0;
    }
    
    .user-message {
        background: #667eea;
        color: white;
        margin-left: 2rem;
    }
    
    .bot-message {
        background: #f0f2f6;
        color: #1a1a1a;
        margin-right: 2rem;
    }
    
    .divider {
        height: 2px;
        background: linear-gradient(90deg, #667eea, #764ba2);
        margin: 1.5rem 0;
        border-radius: 2px;
    }
    
    .badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 50px;
        font-size: 0.85rem;
        font-weight: 500;
    }
    
    .badge-positive { background: #d4edda; color: #155724; }
    .badge-negative { background: #f8d7da; color: #721c24; }
    .badge-neutral { background: #fff3cd; color: #856404; }
    
    .sidebar .stMetric {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
    }
    
    footer {
        text-align: center;
        padding: 1rem;
        color: #666;
        font-size: 0.85rem;
    }
</style>
"""

DARK_MODE_CSS = """
<style>
    .stApp { background-color: #0e1117; }
    .main-header { color: #ffffff; }
    .result-card { background: #1e2128; box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3); }
    .chat-message { border: 1px solid #30363d; }
    .user-message { background: #238636; }
    .bot-message { background: #21262d; color: #e6edf3; }
    .sidebar .stMetric { background: #161b22; }
    .metric-card { background: linear-gradient(135deg, #238636 0%, #2ea043 100%); }
    .badge-positive { background: #238636; color: #ffffff; }
    .badge-negative { background: #da3633; color: #ffffff; }
    .badge-neutral { background: #6e7681; color: #ffffff; }
    footer { color: #8b949e; }
    .stSidebar { background-color: #161b22; }
</style>
"""

def get_css(dark_mode: bool = True) -> str:
    """Get CSS based on theme preference."""
    base_css = CUSTOM_CSS if not dark_mode else DARK_MODE_CSS
    return f"""
    {base_css}
    <script>
    function adjustMainContainer() {{
        const container = document.querySelector('.main-container');
        if (container) {{
            container.style.max-width: 900px;
            margin: 0 auto;
            padding: 1rem;
        }}
    }}
    document.addEventListener('DOMContentLoaded', adjustMainContainer);
    </script>
    """

def get_sentiment_badge_class(sentiment: str) -> str:
    """Get CSS class for sentiment badge."""
    return f"badge badge-{sentiment.lower()}"

def get_card_html(title: str, content: str, icon: str = "") -> str:
    """Generate HTML for a card component."""
    return f"""
    <div class="result-card">
        <h4>{icon} {title}</h4>
        <div>{content}</div>
    </div>
    """