"""
Premium CSS styles for the AI Data Analyst application.
Injects glassmorphism, animations, dark/light mode, and premium typography.
"""
import streamlit as st


def inject_premium_css():
    """Inject all premium CSS styles into the Streamlit app."""
    dark = st.session_state.get("dark_mode", True)
    bg = "#0F0F23" if dark else "#F0F2F6"
    bg2 = "#1A1A3E" if dark else "#FFFFFF"
    text = "#E8E8F0" if dark else "#2D2D3F"
    text2 = "#A0A0C0" if dark else "#6B7280"
    glass_bg = "rgba(30,30,60,0.6)" if dark else "rgba(255,255,255,0.7)"
    glass_border = "rgba(108,99,255,0.3)" if dark else "rgba(0,0,0,0.1)"
    card_bg = "rgba(26,26,62,0.8)" if dark else "rgba(255,255,255,0.9)"
    sidebar_bg = "rgba(15,15,35,0.95)" if dark else "rgba(248,249,254,0.97)"
    input_bg = "rgba(30,30,60,0.4)" if dark else "rgba(240,242,246,0.8)"

    st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* ── Global Reset ─────────────────────────────────────────── */
    *, *::before, *::after {{ font-family: 'Inter', sans-serif !important; }}

    .stApp {{
        background: {bg} !important;
        color: {text} !important;
    }}

    /* ── Sidebar ──────────────────────────────────────────────── */
    section[data-testid="stSidebar"] {{
        background: {sidebar_bg} !important;
        backdrop-filter: blur(20px) !important;
        border-right: 1px solid {glass_border} !important;
    }}
    section[data-testid="stSidebar"] .stMarkdown {{ color: {text} !important; }}

    /* ── Header Hide ──────────────────────────────────────────── */
    header[data-testid="stHeader"] {{ background: transparent !important; }}
    #MainMenu, footer {{ visibility: hidden; }}

    /* ── Cards ─────────────────────────────────────────────────── */
    .premium-card {{
        background: {card_bg};
        backdrop-filter: blur(16px);
        border: 1px solid {glass_border};
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 16px;
        transition: all 0.3s cubic-bezier(0.4,0,0.2,1);
        animation: fadeInUp 0.6s ease-out;
    }}
    .premium-card:hover {{
        transform: translateY(-4px);
        box-shadow: 0 20px 40px rgba(108,99,255,0.15);
        border-color: #6C63FF;
    }}

    /* ── KPI Cards ─────────────────────────────────────────────── */
    .kpi-card {{
        background: linear-gradient(135deg, {card_bg}, rgba(108,99,255,0.1));
        backdrop-filter: blur(16px);
        border: 1px solid {glass_border};
        border-radius: 16px;
        padding: 20px 24px;
        text-align: center;
        transition: all 0.3s ease;
        animation: fadeInUp 0.5s ease-out;
    }}
    .kpi-card:hover {{ transform: translateY(-4px) scale(1.02); }}
    .kpi-value {{
        font-size: 2rem;
        font-weight: 800;
        background: linear-gradient(135deg, #6C63FF, #00D4AA);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 8px 0;
    }}
    .kpi-label {{
        font-size: 0.85rem;
        color: {text2};
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 1px;
    }}
    .kpi-icon {{ font-size: 1.5rem; margin-bottom: 4px; }}

    /* ── Chat ──────────────────────────────────────────────────── */
    .chat-message {{
        background: {card_bg};
        border: 1px solid {glass_border};
        border-radius: 16px;
        padding: 16px 20px;
        margin: 8px 0;
        animation: fadeInUp 0.4s ease-out;
    }}
    .chat-message.user {{
        background: linear-gradient(135deg, rgba(108,99,255,0.2), rgba(108,99,255,0.05));
        border-color: rgba(108,99,255,0.3);
        margin-left: 40px;
    }}
    .chat-message.ai {{
        background: {card_bg};
        margin-right: 40px;
    }}
    .chat-role {{
        font-weight: 700;
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 6px;
    }}
    .chat-role.user-role {{ color: #6C63FF; }}
    .chat-role.ai-role {{ color: #00D4AA; }}

    /* ── Buttons ───────────────────────────────────────────────── */
    .stButton > button {{
        background: linear-gradient(135deg, #6C63FF, #5A52E0) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 10px 24px !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(108,99,255,0.3) !important;
    }}
    .stButton > button:hover {{
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 25px rgba(108,99,255,0.4) !important;
    }}

    /* ── Inputs ────────────────────────────────────────────────── */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div {{
        background: {input_bg} !important;
        border: 1px solid {glass_border} !important;
        border-radius: 12px !important;
        color: {text} !important;
    }}

    /* ── Tabs ──────────────────────────────────────────────────── */
    .stTabs [data-baseweb="tab-list"] {{
        gap: 8px;
        background: transparent;
    }}
    .stTabs [data-baseweb="tab"] {{
        background: {card_bg} !important;
        border-radius: 12px !important;
        border: 1px solid {glass_border} !important;
        color: {text} !important;
        padding: 8px 20px !important;
    }}
    .stTabs [aria-selected="true"] {{
        background: linear-gradient(135deg, #6C63FF, #5A52E0) !important;
        color: white !important;
        border-color: #6C63FF !important;
    }}

    /* ── Expander ──────────────────────────────────────────────── */
    .streamlit-expanderHeader {{
        background: {card_bg} !important;
        border-radius: 12px !important;
        border: 1px solid {glass_border} !important;
        color: {text} !important;
    }}

    /* ── Dataframe ─────────────────────────────────────────────── */
    .stDataFrame {{ border-radius: 12px !important; overflow: hidden; }}

    /* ── Metric ────────────────────────────────────────────────── */
    [data-testid="stMetricValue"] {{
        font-size: 1.8rem !important;
        font-weight: 800 !important;
        background: linear-gradient(135deg, #6C63FF, #00D4AA);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }}
    [data-testid="stMetricLabel"] {{
        color: {text2} !important;
        font-weight: 500 !important;
    }}

    /* ── Scrollbar ─────────────────────────────────────────────── */
    ::-webkit-scrollbar {{ width: 6px; }}
    ::-webkit-scrollbar-track {{ background: transparent; }}
    ::-webkit-scrollbar-thumb {{
        background: rgba(108,99,255,0.3);
        border-radius: 3px;
    }}

    /* ── Animations ────────────────────────────────────────────── */
    @keyframes fadeInUp {{
        from {{ opacity: 0; transform: translateY(20px); }}
        to {{ opacity: 1; transform: translateY(0); }}
    }}
    @keyframes fadeIn {{
        from {{ opacity: 0; }}
        to {{ opacity: 1; }}
    }}
    @keyframes slideInLeft {{
        from {{ opacity: 0; transform: translateX(-30px); }}
        to {{ opacity: 1; transform: translateX(0); }}
    }}
    @keyframes pulse {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.5; }}
    }}
    @keyframes gradientFlow {{
        0% {{ background-position: 0% 50%; }}
        50% {{ background-position: 100% 50%; }}
        100% {{ background-position: 0% 50%; }}
    }}
    @keyframes float {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(-10px); }}
    }}

    .fade-in {{ animation: fadeIn 0.6s ease-out; }}
    .slide-in {{ animation: slideInLeft 0.5s ease-out; }}
    .float-anim {{ animation: float 3s ease-in-out infinite; }}

    /* ── Section Headers ───────────────────────────────────────── */
    .section-header {{
        font-size: 1.5rem;
        font-weight: 700;
        margin: 24px 0 16px 0;
        padding-bottom: 8px;
        border-bottom: 2px solid rgba(108,99,255,0.3);
        background: linear-gradient(135deg, #6C63FF, #00D4AA);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }}

    /* ── Badge ──────────────────────────────────────────────────── */
    .badge {{
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
    }}
    .badge-success {{ background: rgba(78,203,113,0.2); color: #4ECB71; }}
    .badge-warning {{ background: rgba(255,181,71,0.2); color: #FFB547; }}
    .badge-danger {{ background: rgba(255,107,107,0.2); color: #FF6B6B; }}
    .badge-info {{ background: rgba(108,99,255,0.2); color: #6C63FF; }}

    /* ── Landing Page ──────────────────────────────────────────── */
    .hero-title {{
        font-size: 3rem;
        font-weight: 800;
        text-align: center;
        background: linear-gradient(135deg, #6C63FF, #00D4AA, #FFB547);
        background-size: 200% 200%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: gradientFlow 4s ease infinite;
        margin-bottom: 8px;
    }}
    .hero-subtitle {{
        text-align: center;
        color: {text2};
        font-size: 1.1rem;
        margin-bottom: 32px;
    }}

    /* ── Progress bar ──────────────────────────────────────────── */
    .stProgress > div > div > div {{
        background: linear-gradient(135deg, #6C63FF, #00D4AA) !important;
    }}

    /* ── Notification ──────────────────────────────────────────── */
    .notification {{
        background: {card_bg};
        border-left: 4px solid #6C63FF;
        border-radius: 0 12px 12px 0;
        padding: 12px 16px;
        margin: 8px 0;
        animation: slideInLeft 0.4s ease-out;
    }}

    /* ── File uploader ─────────────────────────────────────────── */
    .stFileUploader {{
        border: 2px dashed {glass_border} !important;
        border-radius: 16px !important;
        padding: 20px !important;
    }}
    </style>
    """, unsafe_allow_html=True)


def kpi_card(icon: str, label: str, value, color: str = "#6C63FF"):
    """Render a premium KPI card."""
    return f"""
    <div class="kpi-card">
        <div class="kpi-icon">{icon}</div>
        <div class="kpi-value" style="background: linear-gradient(135deg, {color}, #00D4AA);
             -webkit-background-clip: text; -webkit-text-fill-color: transparent;">{value}</div>
        <div class="kpi-label">{label}</div>
    </div>
    """


def chat_bubble(role: str, content: str):
    """Render a chat message bubble."""
    css_class = "user" if role == "user" else "ai"
    role_class = "user-role" if role == "user" else "ai-role"
    icon = "👤" if role == "user" else "🧠"
    label = "You" if role == "user" else "AI Analyst"
    return f"""
    <div class="chat-message {css_class}">
        <div class="chat-role {role_class}">{icon} {label}</div>
        <div style="font-size:0.95rem;line-height:1.6;">{content}</div>
    </div>
    """


def section_header(text: str):
    """Render a styled section header."""
    return f'<div class="section-header">{text}</div>'


def badge(text: str, variant: str = "info"):
    """Render a styled badge. variant: success|warning|danger|info"""
    return f'<span class="badge badge-{variant}">{text}</span>'
