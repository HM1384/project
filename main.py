import tkinter as tk
from tkinter import messagebox, simpledialog
from modules.file_manager import FileManager
from modules.student import Student
from modules.teacher import Teacher
from dashboard.student_dashboard import StudentDashboard
from dashboard.teacher_dashboard import TeacherDashboard
import os
import hashlib
import jwt
import datetime

# =======================
# پیکربندی اولیه
# =======================
SECRET_KEY = "SuperSecretKey123!"  # برای JWT

# اطمینان از وجود پوشه‌ها و فایل‌ها
os.makedirs("data", exist_ok=True)
for fname in ["students.json", "teachers.json", "courses.json", "thesis.json", "defended.json"]:
    path = os.path.join("data", fname)
    if not os.path.exists(path):
        with open(path, "w") as f:
            f.write("[]")  # JSON خالی

fm = FileManager()


# =======================
# توابع کمکی
# =======================
def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def generate_jwt(user_id: str, role: str) -> str:
    payload = {
        "user_id": user_id,
        "role": role,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
    return token

def verify_jwt(token: str):
    try:
        decoded = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return decoded
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

# =======================
# رابط کاربری ورود و ثبت نام
# =======================
class LoginApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("University Thesis System")
        self.geometry("400x300")
        self.create_widgets()

    def create_widgets(self):
        tk.Label(self, text="University Thesis Management", font=("Arial", 16)).pack(pady=10)

        tk.Label(self, text="Role").pack()
        self.role_var = tk.StringVar(value="student")
        tk.OptionMenu(self, self.role_var, "student", "teacher").pack()

        tk.Label(self, text="User ID").pack()
        self.id_entry = tk.Entry(self)
        self.id_entry.pack()

        tk.Label(self, text="Password").pack()
        self.pw_entry = tk.Entry(self, show="*")
        self.pw_entry.pack()

        tk.Button(self, text="Login", command=self.login).pack(pady=5)
        tk.Button(self, text="Register (Student Only)", command=self.register).pack(pady=5)

    # -----------------------
    # ثبت نام دانشجو
    # -----------------------
    def register(self):
        if self.role_var.get() != "student":
            messagebox.showwarning("Not Allowed", "Only students can register")
            return

        user_id = self.id_entry.get().strip()
        password = self.pw_entry.get().strip()

        if not user_id or not password:
            messagebox.showwarning("Error", "Fill all fields")
            return

        students = fm.read_json("data/students.json")
        if any(s["student_id"]==user_id for s in students):
            messagebox.showwarning("Error", "Student ID already exists")
            return

        name = simpledialog.askstring("Input", "Enter your full name:")
        email = simpledialog.askstring("Input", "Enter your email:")

        new_student = {
            "student_id": user_id,
            "name": name,
            "email": email,
            "password": hash_password(password)
        }
        students.append(new_student)
        fm.write_json("data/students.json", students)
        messagebox.showinfo("Success", "Registration successful! Now login.")

    # -----------------------
    # ورود
    # -----------------------
    def login(self):
        user_id = self.id_entry.get().strip()
        password = self.pw_entry.get().strip()
        role = self.role_var.get()

        if role=="student":
            users = fm.read_json("data/students.json")
            user = next((s for s in users if s["student_id"]==user_id), None)
        else:
            users = fm.read_json("data/teachers.json")
            user = next((t for t in users if t["teacher_id"]==user_id), None)

        if not user:
            messagebox.showerror("Error", "User not found")
            return

        if role=="student" and user["password"] != hash_password(password):
            messagebox.showerror("Error", "Wrong password")
            return

        token = generate_jwt(user_id, role)
        messagebox.showinfo("Success", f"Login successful! Token:\n{token}")

        self.open_dashboard(user_id, role)

    # -----------------------
    # باز کردن داشبورد مناسب
    # -----------------------
    def open_dashboard(self, user_id, role):
        self.destroy()
        root = tk.Tk()
        root.title("Dashboard")
        if role=="student":
            dashboard = StudentDashboard(root, user_id)
        else:
            dashboard = TeacherDashboard(root, user_id)
        dashboard.pack(fill="both", expand=True)
        root.mainloop()


# =======================
# اجرای برنامه
# =======================
if __name__=="__main__":
    app = LoginApp()
    app.mainloop()
