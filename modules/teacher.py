# module/teacher.py
from module.file_manager import load_json, save_json
from module.models import Teacher
from module.notifications import notify_teacher, notify_student
from module.thesis import approve_thesis

TEACHER_FILE = "teachers.json"

def get_teacher(teacher_code):
    teachers = load_json(TEACHER_FILE)
    data = next((t for t in teachers if t["teacher_code"] == teacher_code), None)
    return Teacher.from_dict(data) if data else None

def approve_student_thesis(teacher_code, student_code, course_id):
    approve_thesis(student_code, course_id)
    notify_student(student_code, f"استاد {teacher_code} درخواست پایان‌نامه شما را تایید کرد")
