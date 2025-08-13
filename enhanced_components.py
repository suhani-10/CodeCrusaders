"""
Enhanced UI Components for BRIX
Material Design inspired interactive elements
"""

import streamlit as st

def material_button(label, key=None, help=None, type="primary"):
    """Enhanced Material Design button"""
    button_styles = {
        "primary": "background: #6750A4; color: white;",
        "secondary": "background: #E8DEF8; color: #6750A4;",
        "outline": "background: transparent; color: #6750A4; border: 2px solid #6750A4;"
    }
    
    style = button_styles.get(type, button_styles["primary"])
    
    button_html = f"""
    <style>
    .material-button-{key or 'default'} {{
        {style}
        border: none;
        border-radius: 20px;
        padding: 0.75rem 2rem;
        font-family: 'Roboto', sans-serif;
        font-weight: 500;
        font-size: 0.875rem;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0px 2px 6px rgba(0,0,0,0.15);
        display: inline-block;
        text-decoration: none;
        margin: 0.25rem;
    }}
    
    .material-button-{key or 'default'}:hover {{
        transform: translateY(-2px);
        box-shadow: 0px 4px 8px rgba(0,0,0,0.15);
    }}
    </style>
    """
    st.markdown(button_html, unsafe_allow_html=True)
    
    return st.button(label, key=key, help=help)

def material_metric(label, value, delta=None, delta_color="normal"):
    """Enhanced metric display"""
    delta_html = ""
    if delta:
        color = "#2E7D32" if delta_color == "normal" else "#D32F2F"
        delta_html = f'<div style="color: {color}; font-size: 0.875rem;">{"↗" if delta_color == "normal" else "↘"} {delta}</div>'
    
    metric_html = f"""
    <div style="
        background: #FFFBFE;
        border-radius: 16px;
        padding: 1.5rem;
        margin: 0.5rem 0;
        box-shadow: 0px 1px 3px rgba(0,0,0,0.15);
        border: 1px solid rgba(121, 116, 126, 0.1);
        text-align: center;
    ">
        <div style="color: #49454F; font-size: 0.875rem; margin-bottom: 0.5rem;">{label}</div>
        <div style="color: #1C1B1F; font-size: 2rem; font-weight: 500; margin-bottom: 0.25rem;">{value}</div>
        {delta_html}
    </div>
    """
    st.markdown(metric_html, unsafe_allow_html=True)

def material_progress(value, label=None):
    """Enhanced progress indicator"""
    progress_html = f"""
    <div style="margin: 1rem 0;">
        {f'<div style="color: #49454F; font-size: 0.875rem; margin-bottom: 0.5rem;">{label}</div>' if label else ''}
        <div style="
            background: #E8DEF8;
            border-radius: 10px;
            height: 8px;
            overflow: hidden;
        ">
            <div style="
                background: #6750A4;
                height: 100%;
                width: {value}%;
                border-radius: 10px;
                transition: width 0.3s ease;
            "></div>
        </div>
        <div style="color: #49454F; font-size: 0.75rem; text-align: right; margin-top: 0.25rem;">{value}%</div>
    </div>
    """
    st.markdown(progress_html, unsafe_allow_html=True)

def material_alert(message, type="info", dismissible=False):
    """Material Design alert component"""
    colors = {
        "info": {"bg": "#E3F2FD", "border": "#2196F3", "text": "#0D47A1"},
        "success": {"bg": "#E8F5E8", "border": "#4CAF50", "text": "#1B5E20"},
        "warning": {"bg": "#FFF3E0", "border": "#FF9800", "text": "#E65100"},
        "error": {"bg": "#FFEBEE", "border": "#F44336", "text": "#B71C1C"}
    }
    
    color = colors.get(type, colors["info"])
    
    alert_html = f"""
    <div style="
        background: {color['bg']};
        border-left: 4px solid {color['border']};
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
        color: {color['text']};
        font-family: 'Roboto', sans-serif;
    ">
        {message}
    </div>
    """
    st.markdown(alert_html, unsafe_allow_html=True)