import streamlit as st


def style_background_home():
    st.markdown(
        """
        <style>
            .stApp {
                background:
                    radial-gradient(ellipse at 10% 0%, rgba(224, 227, 255, 0.72), transparent 36%),
                    #f7f8fc !important;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def style_background_dashboard():
    st.markdown(
        """
        <style>
            .stApp {
                background: #f7f8fc !important;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def style_base_layout():
    st.markdown(
        """
        <style>
            :root {
                --snap-primary: #5865f2;
                --snap-primary-dark: #4652d9;
                --snap-violet: #7c3aed;
                --snap-lavender: #e0e3ff;
                --snap-background: #f7f8fc;
                --snap-text: #1e293b;
                --snap-muted: #64748b;
                --snap-border: #e5e9f2;
                --snap-success: #16a34a;
                --snap-warning: #f59e0b;
                --snap-error: #dc2626;
            }

            html, body, .stApp {
                font-family: Inter, ui-sans-serif, system-ui, -apple-system,
                    BlinkMacSystemFont, "Segoe UI", sans-serif;
                color: var(--snap-text);
            }

            .stApp {
                background-color: var(--snap-background);
                color: var(--snap-text);
            }

            header[data-testid="stHeader"] {
                background: transparent;
                height: 0;
                visibility: hidden;
            }

            #MainMenu, footer {
                visibility: hidden;
            }

            .block-container {
                max-width: 1180px;
                padding: 1.5rem clamp(1rem, 3.5vw, 2.75rem) 2.5rem;
            }

            h1, h2, h3, h4 {
                color: var(--snap-text);
                font-family: Inter, ui-sans-serif, system-ui, -apple-system,
                    BlinkMacSystemFont, "Segoe UI", sans-serif;
                letter-spacing: -0.035em;
            }

            h1 {
                font-size: clamp(2rem, 4vw, 3rem) !important;
                font-weight: 750 !important;
                line-height: 1.12 !important;
                margin-bottom: 0.5rem !important;
            }

            h2 {
                font-size: clamp(1.55rem, 3vw, 2.1rem) !important;
                font-weight: 700 !important;
                line-height: 1.2 !important;
            }

            h3, h4 {
                font-weight: 650 !important;
            }

            p, label, [data-testid="stCaptionContainer"] {
                color: var(--snap-muted);
            }

            .home-brand {
                display: flex;
                align-items: center;
                gap: 0.8rem;
                margin: 0.35rem 0 1.8rem;
            }

            .home-brand img {
                width: 52px;
                height: 52px;
                object-fit: contain;
            }

            .home-brand h1 {
                margin: 0 !important;
                color: var(--snap-text);
                font-size: 1.35rem !important;
                font-weight: 800 !important;
                letter-spacing: -0.055em;
                line-height: 0.98 !important;
            }

            .dashboard-brand {
                display: flex;
                align-items: center;
                gap: 0.75rem;
                padding: 0.35rem 0;
            }

            .dashboard-brand img {
                width: 52px;
                height: 52px;
                object-fit: contain;
            }

            .dashboard-brand strong,
            .dashboard-brand span {
                display: block;
            }

            .dashboard-brand strong {
                color: var(--snap-text);
                font-size: 1.25rem;
                font-weight: 750;
                letter-spacing: -0.045em;
            }

            .dashboard-brand span {
                margin-top: 0.1rem;
                color: var(--snap-muted);
                font-size: 0.78rem;
            }

            .home-hero {
                overflow: hidden;
                margin: 0 0 1.75rem;
                padding: clamp(1.5rem, 5vw, 3.5rem);
                border: 1px solid rgba(88, 101, 242, 0.12);
                border-radius: 28px;
                background:
                    radial-gradient(circle at 90% 15%, rgba(124, 58, 237, 0.1), transparent 27%),
                    linear-gradient(135deg, #ffffff 0%, #f0f1ff 100%);
                box-shadow: 0 18px 50px rgba(37, 47, 105, 0.07);
            }

            .home-hero .eyebrow, .portal-eyebrow {
                margin: 0 0 0.75rem;
                color: var(--snap-primary);
                font-size: 0.76rem;
                font-weight: 750;
                letter-spacing: 0.12em;
                text-transform: uppercase;
            }

            .home-hero h1 {
                max-width: 760px;
                margin: 0 0 0.85rem !important;
                font-size: clamp(2.2rem, 6vw, 4.1rem) !important;
            }

            .home-hero h1 span {
                color: var(--snap-primary);
            }

            .home-hero p {
                max-width: 660px;
                margin: 0;
                font-size: clamp(1rem, 1.6vw, 1.12rem);
                line-height: 1.7;
            }

            div[data-testid="stLayoutWrapper"] {
                border: 1px solid var(--snap-border) !important;
                border-radius: 22px !important;
                background: #ffffff !important;
                box-shadow: 0 10px 28px rgba(30, 41, 59, 0.055);
                transition: box-shadow 180ms ease, transform 180ms ease;
            }

            div[data-testid="stLayoutWrapper"]:hover {
                box-shadow: 0 16px 36px rgba(30, 41, 59, 0.09);
                transform: translateY(-2px);
            }

            div[data-testid="stTextInput"] input,
            div[data-testid="stTextArea"] textarea,
            div[data-testid="stNumberInput"] input {
                min-height: 2.8rem;
                border: 1px solid #dce2ed;
                border-radius: 12px;
                background: #ffffff;
                color: var(--snap-text);
                transition: border-color 160ms ease, box-shadow 160ms ease;
            }

            div[data-testid="stTextInput"] input:focus,
            div[data-testid="stTextArea"] textarea:focus,
            div[data-testid="stNumberInput"] input:focus {
                border-color: var(--snap-primary);
                box-shadow: 0 0 0 3px rgba(88, 101, 242, 0.13);
            }

            div[data-baseweb="select"] > div {
                min-height: 2.8rem;
                border-color: #dce2ed;
                border-radius: 12px;
                background: #ffffff;
            }

            div[data-testid="stButton"] > button,
            div[data-testid="stDownloadButton"] > button {
                min-height: 2.65rem;
                border: 1px solid transparent;
                border-radius: 12px;
                font-weight: 650;
                transition: background-color 160ms ease, border-color 160ms ease,
                    box-shadow 160ms ease, transform 160ms ease;
            }

            div[data-testid="stButton"] > button[kind="primary"] *,
            div[data-testid="stButton"] > button[data-testid="stBaseButton-primary"] * {
                color: #ffffff !important;
                -webkit-text-fill-color: #ffffff !important;
            }

            div[data-testid="stButton"] > button[kind="secondary"] *,
            div[data-testid="stButton"] > button[data-testid="stBaseButton-secondary"] * {
                color: var(--snap-text) !important;
                -webkit-text-fill-color: var(--snap-text) !important;
            }

            div[data-testid="stButton"] > button[kind="tertiary"] *,
            div[data-testid="stButton"] > button[data-testid="stBaseButton-tertiary"] * {
                color: var(--snap-primary-dark) !important;
                -webkit-text-fill-color: var(--snap-primary-dark) !important;
            }

            div[data-testid="stButton"] > button[kind="primary"],
            div[data-testid="stButton"] > button[data-testid="stBaseButton-primary"] {
                background: var(--snap-primary);
                color: #ffffff;
                box-shadow: 0 5px 14px rgba(88, 101, 242, 0.2);
            }

            div[data-testid="stButton"] > button[kind="primary"]:hover,
            div[data-testid="stButton"] > button[data-testid="stBaseButton-primary"]:hover {
                border-color: var(--snap-primary-dark);
                background: var(--snap-primary-dark);
                box-shadow: 0 7px 18px rgba(70, 82, 217, 0.24);
                transform: translateY(-1px);
            }

            div[data-testid="stButton"] > button[kind="secondary"],
            div[data-testid="stButton"] > button[data-testid="stBaseButton-secondary"] {
                border-color: #dfe3f0;
                background: #ffffff;
                color: var(--snap-text);
            }

            div[data-testid="stButton"] > button[kind="tertiary"],
            div[data-testid="stButton"] > button[data-testid="stBaseButton-tertiary"] {
                background: #eef0ff;
                color: #4652d9;
            }

            div[data-testid="stButton"] > button:disabled {
                box-shadow: none;
                opacity: 0.52;
                transform: none;
            }

            div[data-testid="stTabs"] button[role="tab"] {
                border-radius: 10px 10px 0 0;
                color: var(--snap-muted);
                font-weight: 600;
            }

            div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
                color: var(--snap-primary);
            }

            div[data-testid="stDataFrame"],
            div[data-testid="stTable"] {
                overflow: hidden;
                border: 1px solid var(--snap-border);
                border-radius: 14px;
                background: #ffffff;
            }

            div[data-testid="stAlert"] {
                border: 1px solid rgba(100, 116, 139, 0.12);
                border-radius: 14px;
            }

            body:has(.dashboard-brand) h1,
            body:has(.dashboard-brand) h2,
            body:has(.dashboard-brand) h3,
            body:has(.dashboard-brand) h4 {
                color: var(--snap-text);
            }

            body:has(.dashboard-brand) [data-testid="stTextInput"] label,
            body:has(.dashboard-brand) [data-testid="stTextArea"] label,
            body:has(.dashboard-brand) [data-testid="stSelectbox"] label,
            body:has(.dashboard-brand) [data-testid="stFileUploader"] label,
            body:has(.dashboard-brand) [data-testid="stCameraInput"] label,
            body:has(.dashboard-brand) [data-testid="stAudioInput"] label {
                color: var(--snap-text);
                font-size: 0.9rem;
                font-weight: 600;
            }

            body:has(.dashboard-brand) input::placeholder,
            body:has(.dashboard-brand) textarea::placeholder {
                color: #94a3b8;
                opacity: 1;
            }

            body:has(.dashboard-brand) [data-testid="stMetric"] {
                min-height: 5.5rem;
                padding: 0.25rem 0.15rem;
            }

            body:has(.dashboard-brand) [data-testid="stMetricLabel"] {
                color: var(--snap-muted);
                font-size: 0.82rem;
                font-weight: 600;
            }

            body:has(.dashboard-brand) [data-testid="stMetricValue"] {
                color: var(--snap-text);
                font-size: clamp(1.45rem, 3vw, 2rem);
                font-weight: 750;
            }

            body:has(.dashboard-brand) [data-testid="stDataFrame"],
            body:has(.dashboard-brand) [data-testid="stTable"] {
                border-color: var(--snap-border);
                background: #ffffff;
            }

            body:has(.dashboard-brand) [data-testid="stAlert"] {
                color: var(--snap-text);
                background: #ffffff;
            }

            body:has(.dashboard-brand) [data-testid="stFileUploader"],
            body:has(.dashboard-brand) [data-testid="stCameraInput"],
            body:has(.dashboard-brand) [data-testid="stAudioInput"] {
                border: 1px solid var(--snap-border);
                background: #ffffff;
                padding: 0.5rem;
            }

            div[data-testid="stFileUploader"],
            div[data-testid="stCameraInput"],
            div[data-testid="stAudioInput"] {
                border-radius: 16px;
            }

            .home-features {
                display: grid;
                grid-template-columns: repeat(3, minmax(0, 1fr));
                gap: 0.9rem;
                margin: 1.6rem 0 0.75rem;
            }

            .home-feature {
                padding: 1rem 1.1rem;
                border: 1px solid var(--snap-border);
                border-radius: 16px;
                background: rgba(255, 255, 255, 0.86);
            }

            .home-feature strong {
                display: block;
                margin-bottom: 0.3rem;
                color: var(--snap-text);
                font-size: 0.95rem;
            }

            .home-feature span {
                color: var(--snap-muted);
                font-size: 0.86rem;
                line-height: 1.5;
            }

            .home-footer {
                display: flex;
                align-items: center;
                justify-content: center;
                gap: 0.55rem;
                margin-top: 2.5rem;
                padding: 1.25rem 0 0.5rem;
                border-top: 1px solid var(--snap-border);
                color: var(--snap-muted);
                font-size: 0.88rem;
            }

            .home-footer p {
                margin: 0;
            }

            .home-footer img {
                width: 23px;
                height: 23px;
                object-fit: contain;
            }

            .dashboard-footer {
                display: flex;
                align-items: center;
                justify-content: center;
                gap: 0.45rem;
                margin-top: 2.5rem;
                padding-top: 1.25rem;
                border-top: 1px solid var(--snap-border);
                color: var(--snap-muted);
                font-size: 0.86rem;
            }

            .dashboard-footer p {
                margin: 0;
            }

            .dashboard-footer img {
                width: 22px;
                height: 22px;
                object-fit: contain;
            }

            @media (max-width: 700px) {
                .block-container {
                    padding: 1rem 1rem 2rem;
                }

                .home-brand {
                    margin-bottom: 1.1rem;
                }

                .home-hero {
                    border-radius: 22px;
                }

                .home-features {
                    grid-template-columns: 1fr;
                }

                div[data-testid="stHorizontalBlock"] {
                    flex-wrap: wrap;
                    gap: 0.75rem;
                }

                div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
                    min-width: min(100%, 240px);
                    flex: 1 1 240px !important;
                }
            }

            @media (prefers-reduced-motion: reduce) {
                *, *::before, *::after {
                    scroll-behavior: auto !important;
                    transition-duration: 0.01ms !important;
                    animation-duration: 0.01ms !important;
                }
            }
        </style>
        """,
        unsafe_allow_html=True,
    )
