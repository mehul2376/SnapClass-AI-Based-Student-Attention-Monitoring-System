
from src.screen.database.config import supabase
import bcrypt

# =========================
# PASSWORD HASHING
# =========================

def hash_pass(pwd):

    return bcrypt.hashpw(
        pwd.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")


# =========================
# PASSWORD VERIFICATION
# =========================

def check_pass(pwd, hashed):

    try:
        return bcrypt.checkpw(
            pwd.encode("utf-8"),
            hashed.encode("utf-8")
        )

    except (ValueError, TypeError):
        return False


# =========================
# CHECK TEACHER EXISTS
# =========================

def check_teacher_exists(username):

    try:

        response = (
            supabase.table("teachers")
            .select("username")
            .eq("username", username)
            .execute()
        )

        return len(response.data) > 0

    except Exception as e:

        print(f"Check Teacher Error: {e}")
        raise


# =========================
# CREATE TEACHER
# =========================

def create_teacher(username, password, name):

    try:

        data = {
            "username": username,
            "password": hash_pass(password),
            "name": name
        }

        response = (
            supabase.table("teachers")
            .insert(data)
            .execute()
        )

        return response.data

    except Exception as e:

        print(f"Create Teacher Error: {e}")
        raise


# =========================
# TEACHER LOGIN
# =========================

def teacher_login(username, password):

    try:

        response = (
            supabase.table("teachers")
            .select("*")
            .eq("username", username)
            .execute()
        )

        if not response.data:
            return None

        teacher = response.data[0]

        if check_pass(password, teacher["password"]):
            return teacher

        return None

    except Exception as e:

        print(f"Teacher Login Error: {e}")
        raise

def get_all_students():
    response = supabase.table("students").select("*").execute()
    return response.data

def create_student(new_name, face_embedding=None, voice_embedding=None):
    data = {'name': new_name, 'face_embedding':face_embedding, "voice_embedding": voice_embedding}
    response = supabase.table('students').insert(data).execute()
    return response.data