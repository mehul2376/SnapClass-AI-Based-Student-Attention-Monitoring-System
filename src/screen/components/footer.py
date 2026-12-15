import streamlit as st

def footer_home():
    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"

    st.markdown(f"""
        <div class="home-footer">
            <img src="{logo_url}" alt="SnapClass logo"/>
            <p>Made for better classroom moments</p>
        </div>
    """, unsafe_allow_html=True)

def footer_dashboard():
    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"

    st.markdown(f"""
        <div class="dashboard-footer">
            <img src="{logo_url}" alt="SnapClass logo"/>
            <p>SnapClass · Smarter attendance, simpler days</p>
        </div>
    """, unsafe_allow_html=True)