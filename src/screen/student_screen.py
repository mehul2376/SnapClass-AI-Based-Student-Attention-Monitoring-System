import time
from html import escape

import streamlit as st
from src.screen.ui.base_layout import (
    style_background_dashboard,
    style_base_layout
)
from src.screen.components.footer import footer_dashboard
from src.screen.components.header import header_dashboard
from PIL import Image
import numpy as np
from src.screen.pipelines.face_pipeline import (
    get_face_embeddings,
    predict_attendance,
    train_classifier,
)
import pandas as pd

from src.screen.database.db import (
    create_student,
    get_all_students,
    get_student_attendance,
    get_student_subjects,
)
from src.screen.pipelines.voice_pipeline import (
    AudioProcessingError,
    get_voice_embedding,
)
from src.screen.components.dialog_enroll import enroll_dialog


def student_dashbord():
    student = st.session_state.student_data
    student_id = student['student_id']
    student_name = escape(str(student.get('name') or 'Student'))
    subjects = get_student_subjects(student_id)
    attendance = get_student_attendance(student_id)

    present_count = sum(bool(record.get('is_present')) for record in attendance)
    attendance_rate = (
        f"{round(present_count / len(attendance) * 100)}%"
        if attendance else "—"
    )

    st.markdown(
        f"""
        <section class="home-hero">
            <p class="eyebrow">Student dashboard</p>
            <h1>Welcome, <span>{student_name}</span></h1>
            <p>Your classes and attendance, all in one place.</p>
        </section>
        """,
        unsafe_allow_html=True,
    )

    metrics = st.columns(4, gap="medium")
    metric_values = (
        ("Enrolled subjects", len(subjects)),
        ("Sessions recorded", len(attendance)),
        ("Present", present_count),
        ("Attendance rate", attendance_rate),
    )
    for column, (label, value) in zip(metrics, metric_values):
        with column:
            with st.container(border=True):
                st.metric(label, value)

    st.divider()
    subject_heading, subject_action = st.columns([3, 1], vertical_alignment="center")
    with subject_heading:
        st.subheader("Your subjects")
        st.caption("Classes you are currently enrolled in.")
    with subject_action:
        if st.button(
            "Join a class",
            type="primary",
            icon=":material/add:",
            width="stretch",
        ):
            enroll_dialog()

    if subjects:
        subject_columns = st.columns(2, gap="medium")
        for index, enrollment in enumerate(subjects):
            subject = enrollment.get('subjects') or {}
            with subject_columns[index % len(subject_columns)]:
                with st.container(border=True):
                    st.subheader(subject.get('name', 'Subject'))
                    st.caption(
                        f"Code: {subject.get('subject_code', '—')} · "
                        f"Section: {subject.get('section', '—')}"
                    )
    else:
        st.info("You haven't joined any subjects yet. Join a class to get started.")

    st.divider()
    st.subheader("Recent attendance")
    if attendance:
        records = []
        for record in attendance:
            records.append({
                "timestamp": record.get('timestamp'),
                "Subject": (record.get('subjects') or {}).get('name', 'Subject'),
                "Status": "✅ Present" if record.get('is_present') else "— Absent",
            })

        attendance_table = pd.DataFrame(records)
        attendance_table["timestamp"] = pd.to_datetime(
            attendance_table["timestamp"],
            errors="coerce",
            utc=True,
        )
        attendance_table = attendance_table.sort_values(
            "timestamp",
            ascending=False,
            na_position="last",
        )
        attendance_table["Date and time"] = attendance_table.pop(
            "timestamp"
        ).dt.strftime("%b %d, %Y · %I:%M %p")
        st.dataframe(
            attendance_table[["Date and time", "Subject", "Status"]],
            width="stretch",
            hide_index=True,
        )
    else:
        st.info("Your attendance records will appear here after your first class.")


def student_screen():

    style_background_dashboard()
    style_base_layout()
    header_dashboard()

    if "student_data" in st.session_state:
        student_dashbord()

        return

    c1, c2 = st.columns(
        2,
        vertical_alignment="center",
        gap="xxlarge"
    )

    with c1:
        pass

    with c2:
        if st.button(
            "GO back to Home",
            type="secondary",
            key="loginbackbtn",
            shortcut="control+backspace"
        ):
            st.session_state["login_type"] = None
            st.rerun()

    st.header("Sign in with your face", text_alignment="center")
    st.space()
    st.space()

    show_registration = False
    photo_source = st.camera_input("Position your face in the center")

    if photo_source is not None:
        image = np.array(Image.open(photo_source).convert('RGB'))

        with st.spinner("AI is scanning"):
            try:
                detected, all_ids, num_faces = predict_attendance(image)
            except ValueError as error:
                st.error(f"Face recognition could not continue: {error}")
                return

            if num_faces == 0:
                st.warning('Face not found')

            elif num_faces > 1:
                st.warning('Multiple faces found')

            else:
                if detected:
                    student_id = list(detected.keys())[0]
                    all_students = get_all_students()

                    student = next(
                        (s for s in all_students if s['student_id'] == student_id),
                        None
                    )

                    if student:
                        st.session_state.is_logged_in = True
                        st.session_state.user_role = 'student'
                        st.session_state.student_data = student

                        st.toast(f'Welcome back {student["name"]}')
                        time.sleep(1)
                        st.rerun()

                else:
                    st.warning('Face not recognized! You might be a new student')
                    show_registration = True

    else:
        st.info('Face not recognized! You might be a new student')
        show_registration = True

    if show_registration:
        with st.container(border=True):
            st.header('Register new profile')
            new_name = st.text_input("Enter your name", placeholder='E.g. Mehul Kumar')

            st.subheader('Optional: voice enrollment')
            st.info('Enroll your voice for voice-only attendance')

            audio_data = None

            try:
                audio_data = st.audio_input(
                    'Record a short phrase like "I am present, my name is Mehul"'
                )
            except Exception as e:
                st.error(f'Audio data failed! {e}')

            if st.button('Create account', type='primary'):

                if not new_name.strip():
                    st.warning('Please enter your name')

                elif photo_source is None:
                    st.warning('Please capture your face first')

                else:
                    with st.spinner('Creating profile...'):

                        img = np.array(Image.open(photo_source).convert('RGB'))

                        encodings = get_face_embeddings(img)

                        if encodings is not None and len(encodings) > 0:
                            face_emb = encodings[0].tolist()

                            voice_emb = None

                            if audio_data is not None:
                                try:
                                    voice_emb = get_voice_embedding(audio_data.getvalue())
                                except AudioProcessingError as error:
                                    st.warning(
                                        f"Voice enrollment was skipped: {error}"
                                    )

                            response_data = create_student(
                                new_name,
                                face_embedding=face_emb,
                                voice_embedding=voice_emb
                            )

                            if response_data:
                                train_classifier()

                                st.session_state.is_logged_in = True
                                st.session_state.user_role = 'student'
                                st.session_state.student_data = response_data[0]

                                st.toast(f'Profile created! Hi {new_name}!')
                                time.sleep(1)
                                st.rerun()

                        else:
                            st.error('Could not capture your facial features for registration')

    footer_dashboard()
