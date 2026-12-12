import streamlit as st

def footer_home():
    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"

    st.markdown(f"""
        <div style= "margin-top:2rem; display:flex; gap:6px; justify-content:center;items-align:center">
        <p> Create With By Mehul</p>
        <img src = '{logo_url}' style='max-height:25px'/>
         </div>
             """, unsafe_allow_html=True)

def footer_dashboard():
    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"

    st.markdown(f"""
        <div style= "margin-top:2rem; display:flex; gap:6px; justify-content:center;items-align:center">
        <p style='color:#000000; !important;'> Create With By Mehul</p>
        <img src = '{logo_url}' style='max-height:25px'/>
         </div>
             """, unsafe_allow_html=True)