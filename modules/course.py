from modules.file_manager import FileManager

class Course:
    def __init__(self, course_id, name, credits):
        self.course_id = course_id
        self.name = name
        self.credits = credits
        self.fm = FileManager()
    def save(self):
        """Save this course into courses.json"""
        record = {
            "Name": self.name,
            "Course ID": self.course_id,
            "Credits": self.credits
        }
        self.fm.append_record("data/courses.json", record, key="course_id")

