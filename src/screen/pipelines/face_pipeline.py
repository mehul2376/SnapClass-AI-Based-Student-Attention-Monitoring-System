import dlib
import numpy as np
import face_recognition_models
from sklearn.svm import SVC
import  streamlit as st

from src.screen.database.db import get_all_students

@st.cache_resource
def load_dlib_models():
    """
    load dlib models for face detection and recognition
    """
    detector = dlib.get_frontal_face_detector()

    sp = dlib.shape_predictor(
        face_recognition_models.pose_predictor_model_location()
    )
    facerec = dlib.face_recognition_model_v1(
        face_recognition_models.face_recognition_model_location()

    )

    return detector, sp , facerec


def get_face_embeddings(image_np):
    image_np = np.asarray(image_np)
    if image_np.ndim != 3 or image_np.shape[2] != 3:
        raise ValueError("Face analysis expects a three-channel RGB image.")
    if image_np.dtype != np.uint8:
        raise ValueError("Face analysis expects an 8-bit RGB image.")
    image_np = np.ascontiguousarray(image_np)

    detector, sp, facerec = load_dlib_models()

    faces = detector(image_np,1)

    encodings = []

    for face in faces:
        shape = sp(image_np,face)
        face_descriptor = facerec.compute_face_descriptor(image_np,shape,1) #128 embeddings

        encodings.append(np.array(face_descriptor))

    return encodings

@st.cache_resource
def get_trained_model():
    """
    train a face reg model"""

    x = []
    y = []

    student_dp = get_all_students()

    if not student_dp:
        return None

    for student in student_dp:
        embedding = student.get("face_embedding")
        if embedding is None:
            continue

        try:
            if len(embedding) == 0:
                continue
            embedding = np.asarray(embedding, dtype=np.float64)
        except (TypeError, ValueError) as error:
            raise ValueError(
                f"Student {student.get('student_id')} has an invalid face profile."
            ) from error

        if embedding.ndim != 1 or embedding.size != 128 or not np.isfinite(embedding).all():
            raise ValueError(
                f"Student {student.get('student_id')} has an invalid face profile. "
                "Please register their face again."
            )

        student_id = student.get("student_id")
        if student_id is None:
            raise ValueError("A face profile is missing its student ID.")

        x.append(embedding)
        y.append(int(student_id))

    if len(x) == 0:
        return None

    clf = None
    if len(set(y)) > 1:
        clf = SVC(kernel='linear', class_weight='balanced')
        clf.fit(x, y)

    return {"clf": clf, "x": x, "y": y}
def train_classifier():
    get_trained_model.clear()
    model_data = get_trained_model()
    return bool(model_data)

def predict_attendance(class_image_np):
    encodings = get_face_embeddings(class_image_np)

    detected_student = {}

    model_data = get_trained_model() 

    if not model_data:
        return detected_student, [],len(encodings)

    clf = model_data['clf']
    x_train = model_data['x']
    y_train = model_data['y']

    all_students = sorted(list(set(y_train)))

    for encoding in encodings:
        if len(all_students) >= 2:
            predicted_id = int(clf.predict([encoding])[0])
        else:
            predicted_id = int(all_students[0])

        student_embeddings = [
            sample for sample, student_id in zip(x_train, y_train)
            if student_id == predicted_id
        ]
        best_match_score = min(
            np.linalg.norm(student_embedding - encoding)
            for student_embedding in student_embeddings
        )

        resemblance_threshold = 0.6

        if best_match_score <= resemblance_threshold:
            detected_student[predicted_id] = True

    return detected_student, all_students, len(encodings)