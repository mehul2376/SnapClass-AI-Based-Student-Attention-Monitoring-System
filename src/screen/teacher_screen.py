
import streamlit as st

from src.screen.components.header import header_dashboard
from src.screen.ui.base_layout import (
    style_background_dashboard,
    style_base_layout
)
from src.screen.components.footer import footer_dashboard
from src.screen.database.db import (
    check_teacher_exists,
    create_teacher,
    teacher_login
)


def teacher_screen():

    style_background_dashboard()
    style_base_layout()

    if (
        'teacher_login_type' not in st.session_state
        or st.session_state.teacher_login_type == "login"
    ):
        teacher_screen_login()

    elif st.session_state.teacher_login_type == "register":
        teacher_screen_register()


# ==============================
# TEACHER LOGIN SCREEN
# ==============================

def teacher_screen_login():

    c1, c2 = st.columns(
        2,
        vertical_alignment='center',
        gap='xxlarge'
    )

    with c1:
        header_dashboard()

    with c2:
        if st.button(
            "GO back to Home",
            type='secondary',
            key='loginbackbtn',
            shortcut="control+backspace"
        ):
            st.session_state['login_type'] = None
            st.rerun()

    st.header(
        'Login using password',
        text_alignment='center'
    )

    st.space()
    st.space()

    teacher_username = st.text_input(
        "Enter username",
        placeholder='ananyaroy'
    )

    teacher_screen_password = st.text_input(
        "Enter password",
        placeholder='Enter your password',
        type='password'
    )

    st.divider()

    btn1, btn2 = st.columns(2)

    with btn1:

        if st.button(
            "Login",
            icon=":material/passkey:",
            shortcut="control+enter",
            width="stretch"
        ):

            if not teacher_username or not teacher_screen_password:
                st.error("Please enter username and password!")

            elif teacher_login(
                teacher_username,
                teacher_screen_password
            ):

                st.toast("Welcome Back", icon="👋")

                import time
                time.sleep(1)

                st.rerun()

            else:
                st.error("Invalid username and password combo")

    with btn2:

        if st.button(
            "Register Instead",
            type="primary",
            icon=":material/passkey:",
            width="stretch"
        ):

            st.session_state.teacher_login_type = 'register'
            st.rerun()

    footer_dashboard()


# ==============================
# TEACHER REGISTRATION FUNCTION
# ==============================

def register_teacher(
    teacher_username,
    teacher_name,
    teacher_pass,
    teacher_pass_confirm
):

    # Check all fields
    if (
        not teacher_username
        or not teacher_name
        or not teacher_pass
        or not teacher_pass_confirm
    ):
        return False, "ALL Fields are required!"

    # Check username
    if check_teacher_exists(teacher_username):
        return False, "Username already taken!"

    # Check password confirmation
    if teacher_pass != teacher_pass_confirm:
        return False, "Password doesn't match!"

    # Create teacher account
    try:

        create_teacher(
            teacher_username,
            teacher_pass,
            teacher_name
        )

        return True, "Successfully Created! Login Now."

    except Exception as e:

        print(f"Teacher Registration Error: {e}")

        return False, "Unexpected Error!"


# ==============================
# TEACHER REGISTRATION SCREEN
# ==============================

def teacher_screen_register():

    c1, c2 = st.columns(
        2,
        vertical_alignment='center',
        gap='xxlarge'
    )

    with c1:
        header_dashboard()

    with c2:

        if st.button(
            "GO back to Home",
            type='secondary',
            key='registerbackbtn',
            shortcut="control+backspace"
        ):

            st.session_state['login_type'] = None
            st.rerun()

    st.header(
        "Register your Teacher Profile",
        text_alignment='center'
    )

    st.space()
    st.space()

    teacher_username = st.text_input(
        "Enter username",
        placeholder='ananyaroy'
    )

    teacher_name = st.text_input(
        "Enter name",
        placeholder='Ananya Roy'
    )

    teacher_screen_password = st.text_input(
        "Enter password",
        placeholder='Enter your password',
        type='password'
    )

    teacher_screen_confirm_password = st.text_input(
        "Confirm password",
        placeholder='Enter your password again',
        type='password'
    )

    st.divider()

    btn1, btn2 = st.columns(2)

    with btn1:

        if st.button(
            "Register now",
            icon=":material/passkey:",
            shortcut="control+enter",
            width="stretch"
        ):

            success, message = register_teacher(
                teacher_username,
                teacher_name,
                teacher_screen_password,
                teacher_screen_confirm_password
            )

            if success:

                st.success(message)

                import time
                time.sleep(2)

                st.session_state.teacher_login_type = "login"
                st.rerun()

            else:

                st.error(message)

    with btn2:

        if st.button(
            "Login Instead",
            type="primary",
            icon=":material/passkey:",
            width="stretch"
        ):

            st.session_state.teacher_login_type = 'login'
            st.rerun()

    footer_dashboard()
