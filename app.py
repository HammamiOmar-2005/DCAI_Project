from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Teacher, Classroom, StudentGroup, Course, Schedule
from simulation import TimetableModel
import pandas as pd
import os

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///school.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.secret_key = "institutional-security-key" # Required for flashing messages
db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/")
def dashboard():
    group_count = StudentGroup.query.count()
    teacher_count = Teacher.query.count()
    room_count = Classroom.query.count()
    schedule_count = Schedule.query.count()
    return render_template("dashboard.html", groups=group_count, teachers=teacher_count, rooms=room_count, schedules=schedule_count)

# --- TEACHERS ---
@app.route("/teachers")
def teachers():
    teachers = Teacher.query.all()
    return render_template("teachers.html", teachers=teachers)

@app.route("/add_teacher", methods=["POST"])
def add_teacher():
    availability_list = request.form.getlist("availability")
    available_days_str = ",".join(availability_list)
    
    teacher = Teacher(
        name=request.form["name"],
        available_days=available_days_str,
        preferred_time="Any", # Slot-specific availability is now in the grid
        max_load=request.form.get("max_load", 5)
    )
    db.session.add(teacher)
    db.session.commit()
    return redirect(url_for("teachers"))

# --- GROUPS ---
@app.route("/groups")
def groups():
    groups = StudentGroup.query.all()
    return render_template("groups.html", groups=groups)

@app.route("/add_group", methods=["POST"])
def add_group():
    group = StudentGroup(
        program=request.form["program"],
        year=request.form["year"],
        group_size=request.form["group_size"]
    )
    db.session.add(group)
    db.session.commit()
    return redirect(url_for("groups"))

# --- CLASSROOMS ---
@app.route("/classrooms")
def classrooms():
    rooms = Classroom.query.all()
    return render_template("classrooms.html", classrooms=rooms)

@app.route("/add_classroom", methods=["POST"])
def add_classroom():
    room = Classroom(
        name=request.form["name"],
        capacity=request.form["capacity"],
        equipment=request.form["equipment"]
    )
    db.session.add(room)
    db.session.commit()
    return redirect(url_for("classrooms"))

# --- COURSES ---
@app.route("/courses")
def courses():
    courses = Course.query.all()
    teachers = Teacher.query.all()
    groups = StudentGroup.query.all()
    return render_template("courses.html", courses=courses, teachers=teachers, groups=groups)

@app.route("/add_course", methods=["POST"])
def add_course():
    teacher_id = request.form["teacher_id"]
    teacher = Teacher.query.get(teacher_id)
    
    # Check if teacher reached their max load
    if teacher and len(teacher.courses) >= teacher.max_load:
        flash(f"Constraint Violation: Professor {teacher.name} has reached their maximum weekly course limit ({teacher.max_load}).", "error")
        return redirect(url_for("courses"))

    course = Course(
        course_name=request.form["course_name"],
        teacher_id=teacher_id,
        group_id=request.form["group_id"],
        required_room_type=request.form["required_room_type"]
    )
    db.session.add(course)
    db.session.commit()
    flash(f"Success: Course '{course.course_name}' has been assigned to {teacher.name}.", "success")
    return redirect(url_for("courses"))

# --- SIMULATION ---
@app.route("/generate_timetable")
def generate_timetable():
    # Load data from DB
    teachers = Teacher.query.all()
    groups = StudentGroup.query.all()
    rooms = Classroom.query.all()
    courses = Course.query.all()
    
    if not (teachers and groups and rooms and courses):
        flash("System Error: Please ensure Faculty, Student Groups, Facilities, and Courses are all populated before generating.", "error")
        return redirect(url_for("dashboard"))

    # Initialize MAS Model
    model = TimetableModel(teachers, groups, rooms, courses)
    generated_schedule = model.run_simulation()
    
    # Save to DB
    Schedule.query.delete() # Clear old schedule
    for item in generated_schedule:
        s = Schedule(
            course_id=item['course_id'],
            room_id=item['room_id'],
            day=item['day'],
            time_slot=item['time_slot']
        )
        db.session.add(s)
    db.session.commit()
    
    return redirect(url_for("view_timetable"))

@app.route("/timetable")
def view_timetable():
    schedules = Schedule.query.all()
    teachers = Teacher.query.all()
    groups = StudentGroup.query.all()
    return render_template("timetable.html", schedules=schedules, teachers=teachers, groups=groups)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=False)  # ← CRITICAL: host='0.0.0.0'