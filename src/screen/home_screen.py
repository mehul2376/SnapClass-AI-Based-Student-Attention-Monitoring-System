import streamlit as st
from src.screen.components.header import header_home
from src.screen.components.footer import footer_home
from src.screen.ui.base_layout import style_base_layout, style_background_home
def home_screen():
    header_home()
    style_background_home()
    style_base_layout()

    st.markdown(
        """
        <section class="home-hero">
            <p class="eyebrow">AI-powered classroom attendance</p>
            <h1>More time for teaching.<br/><span>Less time taking attendance.</span></h1>
            <p>SnapClass brings face and voice recognition together to make classroom attendance simple, accurate, and effortless.</p>
        </section>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2, gap="large")

    with col1:
        with st.container(border=True):
            st.image("https://i.ibb.co/844D9Lrt/mascot-student.png", width=96)
            st.markdown('<p class="portal-eyebrow">For learners</p>', unsafe_allow_html=True)
            st.subheader("Student portal")
            st.write("Join your classes and keep your attendance journey in one place.")
            if st.button('Continue as a student', type='primary', icon=':material/arrow_outward:', icon_position='right', width='stretch'):
                st.session_state['login_type']='student'
                st.rerun()

    with col2:
        with st.container(border=True):
            st.image("https://i.ibb.co/CsmQQV6X/mascot-prof.png", width=105)
            st.markdown('<p class="portal-eyebrow">For educators</p>', unsafe_allow_html=True)
            st.subheader("Teacher portal")
            st.write("Manage your classes and take attendance with AI-powered tools.")
            if st.button('Continue as a teacher', type='primary', icon=':material/arrow_outward:', icon_position='right', width='stretch'):
                st.session_state['login_type']='teacher'
                st.rerun()

    st.markdown(
        """
        <section class="home-features" aria-label="SnapClass features">
            <div class="home-feature"><strong>AI-assisted attendance</strong><span>Face and voice workflows designed for the classroom.</span></div>
            <div class="home-feature"><strong>Simple class management</strong><span>Keep subjects, students, and attendance together.</span></div>
            <div class="home-feature"><strong>Built for real classrooms</strong><span>Quick to use on laptops, tablets, and phones.</span></div>
        </section>
        """,
        unsafe_allow_html=True,
    )
    footer_home()