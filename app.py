from flask import Flask, render_template, request, redirect
import json
import os

app = Flask(__name__)

DATA_FILE = "data.json"


def load_students():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []



def save_students(students):
    with open(DATA_FILE, "w") as file:
        json.dump(students, file, indent=4)


@app.route("/")
def index():
    students = load_students()
    return render_template("index.html", students=students)


@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        student = {
            "id": request.form["id"],
            "name": request.form["name"],
            "marks": request.form["marks"]
        }

        students = load_students()
        students.append(student)
        save_students(students)

        return redirect("/")

    return render_template("add_student.html")


@app.route("/delete/<student_id>")
def delete_student(student_id):
    students = load_students()

    students = [student for student in students if student["id"] != student_id]

    save_students(students)

    return redirect("/")


@app.route("/search", methods=["GET", "POST"])
def search_student():
    student_data = None

    if request.method == "POST":
        search_id = request.form["id"]
        students = load_students()
        for student in students:

            if student["id"] == search_id:

                student_data = student
                break

    return render_template(
        "search_student.html",
        student=student_data
    )

if __name__ == "__main__":
    app.run(debug=True)