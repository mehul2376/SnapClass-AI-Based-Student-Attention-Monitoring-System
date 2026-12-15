
import streamlit as st


def header_home():
    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"

    st.markdown(f"""
        <div class="home-brand">
            <img src="{logo_url}" alt="SnapClass logo"/>
            <h1>SnapClass</h1>
        </div>
    """, unsafe_allow_html=True)


def header_dashboard():
    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"

    st.markdown(f"""
        <div class="dashboard-brand">
            <img src="{logo_url}" alt="SnapClass logo"/>
            <div>
                <strong>SnapClass</strong>
                <span>Classroom, in sync.</span>
            </div>
        </div>
    """, unsafe_allow_html=True)
