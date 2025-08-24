from modules.file_manager import FileManager

class Student:
    def __init__(self, student_id, name, major, year):
        self.student_id= student_id
        self.name= name
        self.major= major
        self.year= year
        self.fm= FileManager()
    def save(self):
        record = {
            "Name": self.name,
            "Student ID": self.student_id,
            "Major": self.major,
            "Year": self.year
        }
        self.fm.append_record("data/students.json", record, key="student_id")






