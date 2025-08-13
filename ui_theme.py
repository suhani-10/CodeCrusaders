"""
Material Design UI Theme for BRIX
Sophisticated Google Material You inspired theme
"""

import streamlit as st

def apply_material_theme():
    """Apply Material Design theme to Streamlit"""
    
    # Material Design 3 Color Palette
    material_css = """
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500;700&display=swap');
    
    /* Root Variables - Material You Colors */
    :root {
        --md-primary: #6750A4;
        --md-primary-container: #EADDFF;
        --md-secondary: #625B71;
        --md-secondary-container: #E8DEF8;
        --md-tertiary: #7D5260;
        --md-surface: #FFFBFE;
        --md-surface-variant: #F4EFF4;
        --md-on-surface: #1C1B1F;
        --md-on-surface-variant: #49454F;
        --md-outline: #79747E;
        --md-shadow: rgba(0,0,0,0.15);
        --md-elevation-1: 0px 1px 3px var(--md-shadow);
        --md-elevation-2: 0px 2px 6px var(--md-shadow);
        --md-elevation-3: 0px 4px 8px var(--md-shadow);
    }
    
    /* Main App Container */
    .main .block-container {
        padding: 2rem 3rem;
        max-width: 1200px;
        background: var(--md-surface);
    }
    
    /* Header Styling */
    h1 {
        font-family: 'Roboto', sans-serif;
        font-weight: 500;
        color: var(--md-primary);
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
        text-align: center;
    }
    
    /* Sidebar Material Design */
    .css-1d391kg {
        background: linear-gradient(135deg, var(--md-primary-container), var(--md-secondary-container));
        border-radius: 0 24px 24px 0;
    }
    
    .css-1d391kg .css-17eq0hr {
        color: var(--md-on-surface);
        font-family: 'Roboto', sans-serif;
        font-weight: 500;
    }
    
    /* Radio Button Material Design */
    .stRadio > div {
        background: var(--md-surface);
        border-radius: 16px;
        padding: 1rem;
        box-shadow: var(--md-elevation-1);
        margin: 0.5rem 0;
    }
    
    .stRadio > div > label {
        font-family: 'Roboto', sans-serif;
        font-weight: 400;
        color: var(--md-on-surface);
        padding: 0.75rem 1rem;
        border-radius: 12px;
        transition: all 0.2s ease;
    }
    
    .stRadio > div > label:hover {
        background: var(--md-primary-container);
        transform: translateY(-1px);
    }
    
    /* Button Material Design */
    .stButton > button {
        background: var(--md-primary);
        color: white;
        border: none;
        border-radius: 20px;
        padding: 0.75rem 2rem;
        font-family: 'Roboto', sans-serif;
        font-weight: 500;
        font-size: 0.875rem;
        letter-spacing: 0.1px;
        box-shadow: var(--md-elevation-2);
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        background: #5A47A0;
        box-shadow: var(--md-elevation-3);
        transform: translateY(-2px);
    }
    
    /* Input Fields Material Design */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        border: 2px solid var(--md-outline);
        border-radius: 12px;
        padding: 1rem;
        font-family: 'Roboto', sans-serif;
        background: var(--md-surface);
        transition: all 0.2s ease;
    }
    
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: var(--md-primary);
        box-shadow: 0 0 0 3px rgba(103, 80, 164, 0.1);
    }
    
    /* File Uploader Material Design */
    .stFileUploader > div {
        border: 2px dashed var(--md-outline);
        border-radius: 16px;
        padding: 2rem;
        background: var(--md-surface-variant);
        text-align: center;
        transition: all 0.2s ease;
    }
    
    .stFileUploader > div:hover {
        border-color: var(--md-primary);
        background: var(--md-primary-container);
    }
    
    /* Cards/Containers */
    .element-container > div {
        background: var(--md-surface);
        border-radius: 16px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: var(--md-elevation-1);
        border: 1px solid rgba(121, 116, 126, 0.1);
    }
    
    /* Success/Error Messages */
    .stSuccess {
        background: #D1E7DD;
        border: 1px solid #A3CFBB;
        border-radius: 12px;
        padding: 1rem;
        color: #0A3622;
    }
    
    .stError {
        background: #F8D7DA;
        border: 1px solid #F1AEB5;
        border-radius: 12px;
        padding: 1rem;
        color: #58151C;
    }
    
    .stInfo {
        background: var(--md-primary-container);
        border: 1px solid var(--md-primary);
        border-radius: 12px;
        padding: 1rem;
        color: var(--md-on-surface);
    }
    
    /* Progress Bar */
    .stProgress > div > div {
        background: var(--md-primary);
        border-radius: 10px;
        height: 8px;
    }
    
    /* Dataframe Styling */
    .stDataFrame {
        border-radius: 12px;
        overflow: hidden;
        box-shadow: var(--md-elevation-2);
    }
    
    /* Spinner */
    .stSpinner > div {
        border-color: var(--md-primary);
    }
    
    /* Slider */
    .stSlider > div > div > div {
        background: var(--md-primary);
    }
    
    /* Selectbox */
    .stSelectbox > div > div {
        border-radius: 12px;
        border: 2px solid var(--md-outline);
    }
    
    /* Form Container */
    .stForm {
        background: var(--md-surface);
        border-radius: 20px;
        padding: 2rem;
        box-shadow: var(--md-elevation-2);
        border: 1px solid rgba(121, 116, 126, 0.1);
    }
    
    /* Chat Messages */
    .chat-message {
        background: var(--md-surface-variant);
        border-radius: 16px;
        padding: 1rem 1.5rem;
        margin: 0.5rem 0;
        box-shadow: var(--md-elevation-1);
        font-family: 'Roboto', sans-serif;
    }
    
    .user-message {
        background: var(--md-primary-container);
        margin-left: 2rem;
    }
    
    .bot-message {
        background: var(--md-secondary-container);
        margin-right: 2rem;
    }
    
    /* Floating Action Button Style */
    .fab {
        position: fixed;
        bottom: 2rem;
        right: 2rem;
        width: 56px;
        height: 56px;
        background: var(--md-primary);
        border-radius: 50%;
        box-shadow: var(--md-elevation-3);
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-size: 1.5rem;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .fab:hover {
        transform: scale(1.1);
        box-shadow: 0px 8px 16px var(--md-shadow);
    }
    
    /* Hide Streamlit Branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Custom Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: var(--md-surface-variant);
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: var(--md-outline);
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: var(--md-primary);
    }
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .main .block-container {
            padding: 1rem;
        }
        
        h1 {
            font-size: 2rem;
        }
        
        .css-1d391kg {
            border-radius: 0;
        }
    }
    </style>
    """
    
    st.markdown(material_css, unsafe_allow_html=True)

def create_material_header(title, subtitle=None, icon="🧠"):
    """Create Material Design header"""
    header_html = f"""
    <div style="
        background: linear-gradient(135deg, #6750A4, #7D5260);
        padding: 2rem;
        border-radius: 20px;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0px 4px 8px rgba(0,0,0,0.15);
    ">
        <h1 style="
            color: white;
            font-size: 2.5rem;
            margin: 0;
            font-weight: 500;
        ">{icon} {title}</h1>
        {f'<p style="color: rgba(255,255,255,0.8); font-size: 1.1rem; margin: 0.5rem 0 0 0;">{subtitle}</p>' if subtitle else ''}
    </div>
    """
    st.markdown(header_html, unsafe_allow_html=True)

def create_material_card(content, title=None, icon=None):
    """Create Material Design card"""
    card_html = f"""
    <div style="
        background: #FFFBFE;
        border-radius: 16px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0px 1px 3px rgba(0,0,0,0.15);
        border: 1px solid rgba(121, 116, 126, 0.1);
    ">
        {f'<h3 style="color: #6750A4; margin-top: 0;">{icon + " " if icon else ""}{title}</h3>' if title else ''}
        {content}
    </div>
    """
    st.markdown(card_html, unsafe_allow_html=True)

def create_chat_message(message, is_user=False):
    """Create Material Design chat message"""
    message_class = "user-message" if is_user else "bot-message"
    icon = "👤" if is_user else "🤖"
    
    message_html = f"""
    <div class="chat-message {message_class}" style="
        background: {'#EADDFF' if is_user else '#E8DEF8'};
        border-radius: 16px;
        padding: 1rem 1.5rem;
        margin: 0.5rem {'0 0 2rem' if is_user else '2rem 0 0'};
        box-shadow: 0px 1px 3px rgba(0,0,0,0.15);
        font-family: 'Roboto', sans-serif;
    ">
        <strong>{icon} {'You' if is_user else 'BRIX'}:</strong><br>
        {message}
    </div>
    """
    st.markdown(message_html, unsafe_allow_html=True)

def create_feature_grid(features):
    """Create Material Design feature grid"""
    cols = st.columns(2)
    for i, (icon, title, desc) in enumerate(features):
        with cols[i % 2]:
            feature_html = f"""
            <div style="
                background: #F4EFF4;
                border-radius: 12px;
                padding: 1.5rem;
                margin: 0.5rem 0;
                text-align: center;
                transition: transform 0.2s ease;
                border: 1px solid rgba(121, 116, 126, 0.1);
            ">
                <div style="font-size: 2rem; margin-bottom: 0.5rem;">{icon}</div>
                <h4 style="color: #6750A4; margin: 0.5rem 0;">{title}</h4>
                <p style="color: #49454F; margin: 0; font-size: 0.9rem;">{desc}</p>
            </div>
            """
            st.markdown(feature_html, unsafe_allow_html=True)