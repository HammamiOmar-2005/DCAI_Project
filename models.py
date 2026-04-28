from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# ----------------------------
# Teacher Table
# ----------------------------
class Teacher(db.Model):
    __tablename__ = "teachers"
    teacher_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    available_days = db.Column(db.Text) # Stored as comma-separated "Day|Slot"
    preferred_time = db.Column(db.String(50))  # e.g., "Morning"
    max_load = db.Column(db.Integer, default=5) # Max courses per week
    
    courses = db.relationship("Course", backref="teacher", lazy=True)

# ----------------------------
# StudentGroup Table
# ----------------------------
class StudentGroup(db.Model):
    __tablename__ = "student_groups"
    group_id = db.Column(db.Integer, primary_key=True)
    program = db.Column(db.String(100), nullable=False)
    year = db.Column(db.Integer, nullable=False)
    group_size = db.Column(db.Integer, nullable=False)
    
    courses = db.relationship("Course", backref="group", lazy=True)

# ----------------------------
# Classroom Table
# ----------------------------
class Classroom(db.Model):
    __tablename__ = "classrooms"
    room_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    capacity = db.Column(db.Integer)
    equipment = db.Column(db.String(200)) # e.g., "Projector, Labs"
    
    sessions = db.relationship("Schedule", backref="room", lazy=True)

# ----------------------------
# Course Table
# ----------------------------
class Course(db.Model):
    __tablename__ = "courses"
    course_id = db.Column(db.Integer, primary_key=True)
    course_name = db.Column(db.String(100), nullable=False)
    teacher_id = db.Column(db.Integer, db.ForeignKey("teachers.teacher_id"), nullable=False)
    group_id = db.Column(db.Integer, db.ForeignKey("student_groups.group_id"), nullable=False)
    required_room_type = db.Column(db.String(100))
    
    sessions = db.relationship("Schedule", backref="course", lazy=True)

# ----------------------------
# Schedule Table (The Timetable)
# ----------------------------
class Schedule(db.Model):
    __tablename__ = "schedule"
    session_id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey("courses.course_id"), nullable=False)
    room_id = db.Column(db.Integer, db.ForeignKey("classrooms.room_id"), nullable=False)
    day = db.Column(db.String(20), nullable=False)      # e.g., "Monday"
    time_slot = db.Column(db.String(20), nullable=False) # e.g., "08:00-10:00"