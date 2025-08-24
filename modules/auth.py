# module/auth.py
import jwt
import datetime
from modules.models import Student, Teacher
from modules.file_manager import load_json, save_json

SECRET_KEY = "supersecretkey123"  # برای JWT، می‌توان آن را ایمن تر ذخیره کرد
STUDENT_FILE = "students.json"
TEACHER_FILE = "teachers.json"


def register_student(name, student_code, password, email):
    students = load_json(STUDENT_FILE)
    if any(s["student_code"] == student_code for s in students):
        raise ValueError("این کد دانشجویی قبلا ثبت شده است")
    student = Student(student_code, name, password, email)
    students.append(student.to_dict())
    save_json(STUDENT_FILE, students)
    return student


def login_student(student_code, password):
    students = load_json(STUDENT_FILE)
    hashed = Student.hash_password(password)
    student_data = next((s for s in students if s["student_code"] == student_code and s["password_hash"] == hashed), None)
    if not student_data:
        raise ValueError("کد دانشجویی یا رمز اشتباه است")
    token = jwt.encode({"student_code": student_code, "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)}, SECRET_KEY, algorithm="HS256")
    return token


def login_teacher(teacher_code):
    teachers = load_json(TEACHER_FILE)
    teacher_data = next((t for t in teachers if t["teacher_code"] == teacher_code), None)
    if not teacher_data:
        raise ValueError("کد استاد اشتباه است")
    token = jwt.encode({"teacher_code": teacher_code, "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)}, SECRET_KEY, algorithm="HS256")
    return token
