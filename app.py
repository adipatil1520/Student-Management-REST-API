
from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

API_KEY = "student123"
DATABASE = "students.db"


# Database connection
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create database table
def create_table():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            course TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


create_table()


# API authentication
def authenticate():
    return request.headers.get("X-API-Key") == API_KEY


# Home endpoint
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to Student Management REST API"
    })


# Add student
@app.route("/students", methods=["POST"])
def add_student():
    if not authenticate():
        return jsonify({"error": "Unauthorized access"}), 401

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON object required"}), 400

    name = data.get("name")
    email = data.get("email")
    course = data.get("course")

    if not all(isinstance(x, str) and x.strip()
               for x in [name, email, course]):
        return jsonify({"error": "All fields are required"}), 400

    if "@" not in email:
        return jsonify({"error": "Invalid email address"}), 400

    conn = get_db()

    try:
        cursor = conn.execute(
            "INSERT INTO students (name, email, course) VALUES (?, ?, ?)",
            (name.strip(), email.strip(), course.strip())
        )
        conn.commit()

        return jsonify({
            "message": "Student added successfully",
            "student_id": cursor.lastrowid
        }), 201

    except sqlite3.IntegrityError:
        return jsonify({"error": "Email already exists"}), 409

    finally:
        conn.close()


# View all students
@app.route("/students", methods=["GET"])
def get_students():
    if not authenticate():
        return jsonify({"error": "Unauthorized access"}), 401

    conn = get_db()
    students = conn.execute(
        "SELECT * FROM students"
    ).fetchall()
    conn.close()

    return jsonify([dict(row) for row in students]), 200


# View student by ID
@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    if not authenticate():
        return jsonify({"error": "Unauthorized access"}), 401

    conn = get_db()
    student = conn.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    ).fetchone()
    conn.close()

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    return jsonify(dict(student)), 200


# Update student
@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    if not authenticate():
        return jsonify({"error": "Unauthorized access"}), 401

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON object required"}), 400

    fields = ["name", "email", "course"]

    if not all(
        isinstance(data.get(field), str) and data[field].strip()
        for field in fields
    ):
        return jsonify({"error": "All fields are required"}), 400

    if "@" not in data["email"]:
        return jsonify({"error": "Invalid email address"}), 400

    conn = get_db()

    try:
        cursor = conn.execute("""
            UPDATE students
            SET name = ?, email = ?, course = ?
            WHERE id = ?
        """, (
            data["name"].strip(),
            data["email"].strip(),
            data["course"].strip(),
            student_id
        ))

        conn.commit()

        if cursor.rowcount == 0:
            return jsonify({"error": "Student not found"}), 404

        return jsonify({
            "message": "Student updated successfully"
        }), 200

    except sqlite3.IntegrityError:
        return jsonify({"error": "Email already exists"}), 409

    finally:
        conn.close()


# Delete student
@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    if not authenticate():
        return jsonify({"error": "Unauthorized access"}), 401

    conn = get_db()
    cursor = conn.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )
    conn.commit()
    deleted = cursor.rowcount
    conn.close()

    if deleted == 0:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({
        "message": "Student deleted successfully"
    }), 200


if __name__ == "__main__":
    app.run(debug=False)
  
