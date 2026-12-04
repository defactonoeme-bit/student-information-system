import os

from flask import Flask, request, render_template
from dotenv import load_dotenv
from supabase import create_client, Client


# ==========================================
# LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")


# ==========================================
# CHECK SUPABASE CONFIGURATION
# ==========================================

if not SUPABASE_URL or not SUPABASE_KEY:
    raise RuntimeError(
        "SUPABASE_URL or SUPABASE_KEY is missing from .env"
    )


# ==========================================
# CONNECT TO SUPABASE
# ==========================================

supabase: Client = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)


# ==========================================
# CREATE FLASK APP
# ==========================================

app = Flask(__name__)


# ==========================================
# HOME PAGE
# ==========================================

@app.route("/")
def home():
    return render_template("index.html")


# ==========================================
# HEALTH CHECK
# ==========================================

@app.route("/api/health")
def health():
    return {
        "status": "ok",
        "message": "Flask is connected to Supabase configuration."
    }


# ==========================================
# SHOW ALL STUDENTS
# ==========================================

@app.route("/api/students", methods=["GET"])
def get_students():

    response = (
        supabase
        .table("students")
        .select("*")
        .order("id")
        .execute()
    )

    return {
        "students": response.data
    }


# ==========================================
# ADD STUDENT
# ==========================================

@app.route("/api/students", methods=["POST"])
def add_student():

    data = request.get_json()

    student = {
        "student_id": data.get("student_id"),
        "first_name": data.get("first_name"),
        "last_name": data.get("last_name"),
        "email": data.get("email"),
        "course": data.get("course")
    }

    response = (
        supabase
        .table("students")
        .insert(student)
        .execute()
    )

    return {
        "message": "Student added successfully!",
        "student": response.data
    }, 201


# ==========================================
# UPDATE STUDENT
# ==========================================

@app.route("/api/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):

    data = request.get_json()

    student = {
        "student_id": data.get("student_id"),
        "first_name": data.get("first_name"),
        "last_name": data.get("last_name"),
        "email": data.get("email"),
        "course": data.get("course")
    }

    response = (
        supabase
        .table("students")
        .update(student)
        .eq("id", student_id)
        .execute()
    )

    return {
        "message": "Student updated successfully!",
        "student": response.data
    }


# ==========================================
# DELETE STUDENT
# ==========================================

@app.route("/api/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):

    response = (
        supabase
        .table("students")
        .delete()
        .eq("id", student_id)
        .execute()
    )

    return {
        "message": "Student deleted successfully!",
        "student": response.data
    }


# ==========================================
# RUN FLASK
# ==========================================

if __name__ == "__main__":
    app.run(debug=True)