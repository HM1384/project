# module/notification.py
from datetime import datetime

notifications = []

def notify_student(student_code, message):
    notifications.append({
        "user": student_code,
        "role": "student",
        "message": message,
        "time": datetime.now().isoformat()
    })

def notify_teacher(teacher_code, message):
    notifications.append({
        "user": teacher_code,
        "role": "teacher",
        "message": message,
        "time": datetime.now().isoformat()
    })

def get_notifications(user_code, role):
    return [n for n in notifications if n["user"] == user_code and n["role"] == role]
