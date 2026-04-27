from flask import Flask, render_template, request, jsonify
from supabase import create_client
from dotenv import load_dotenv
import os

# Load .env file
env_path = os.path.join(os.getcwd(), ".env")
load_dotenv(env_path)

# Read Supabase credentials
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# Debug check
print("SUPABASE_URL =", SUPABASE_URL)
print("SUPABASE_KEY exists =", SUPABASE_KEY is not None)

# Connect to Supabase
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# Create Flask app
app = Flask(__name__)

# Home Page
@app.route('/')
def home():
    return render_template('index.html')


# Dashboard Page ✅ (CORRECT PLACE)
@app.route('/dashboard')
def dashboard():

    response = supabase.table("students").select("*").execute()

    students = response.data

    total_students = len(students)

    courses = {}

    for student in students:

        course = student["course"]

        if course in courses:
            courses[course] += 1
        else:
            courses[course] = 1

    return render_template(
        'dashboard.html',
        total_students=total_students,
        courses=courses
    )


# CREATE Student
@app.route('/students', methods=['POST'])
def create_student():

    data = request.json

    student = {
        "name": data["name"],
        "email": data["email"],
        "course": data["course"]
    }

    response = supabase.table("students").insert(student).execute()

    return jsonify(response.data)


# READ Students
@app.route('/students', methods=['GET'])
def get_students():

    response = supabase.table("students").select("*").execute()

    return jsonify(response.data)


# DELETE Student
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):

    response = (
        supabase
        .table("students")
        .delete()
        .eq("id", id)
        .execute()
    )

    return jsonify(response.data)


# Run Server ✅ (ALWAYS LAST)
if __name__ == '__main__':
    print("Starting Flask Server...")
    app.run(debug=True)