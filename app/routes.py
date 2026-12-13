from flask import Blueprint, current_app, render_template, request, redirect, url_for, flash
from .models import get_connection

main = Blueprint("main", __name__)

@main.route("/")
def index():
    connection = get_connection(current_app.config["DATABASE"])
    students = connection.execute("SELECT * FROM students ORDER BY id").fetchall()
    connection.close()
    return render_template("index.html", students=students)

@main.route("/add", methods=["POST"])
def add_student():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    course = request.form.get("course", "").strip()
    if not name or not email or not course:
        flash("All fields are required.")
        return redirect(url_for("main.index"))
    connection = get_connection(current_app.config["DATABASE"])
    connection.execute(
        "INSERT INTO students (name, email, course) VALUES (?, ?, ?)",
        (name, email, course)
    )
    connection.commit()
    connection.close()
    flash("Student added.")
    return redirect(url_for("main.index"))

@main.route("/update/<int:student_id>", methods=["POST"])
def update_student(student_id):
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    course = request.form.get("course", "").strip()
    if not name or not email or not course:
        flash("All fields are required.")
        return redirect(url_for("main.index"))
    connection = get_connection(current_app.config["DATABASE"])
    connection.execute(
        "UPDATE students SET name=?, email=?, course=? WHERE id=?",
        (name, email, course, student_id)
    )
    connection.commit()
    connection.close()
    flash("Student updated.")
    return redirect(url_for("main.index"))

@main.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    connection = get_connection(current_app.config["DATABASE"])
    connection.execute("DELETE FROM students WHERE id=?", (student_id,))
    connection.commit()
    connection.close()
    flash("Student deleted.")
    return redirect(url_for("main.index"))
