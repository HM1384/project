from modules.file_manager import FileManager

class Thesis:
    def __init__(self, thesis_id, title, student_id, teacher_id, status="pending"):
        self.thesis_id = thesis_id
        self.title = title
        self.student_id = student_id
        self.teacher_id = teacher_id
        self.status = status  
        self.fm = FileManager()
    def save(self):
        record = {
            "thesis_id": self.thesis_id,
            "title": self.title,
            "student_id": self.student_id,
            "teacher_id": self.teacher_id,
            "status": self.status
        }
        self.fm.append_record("data/thesis.json", record, key="thesis_id")
    def update_status(self, new_status):
        data = self.fm.read_json("data/thesis.json")
        for thesis in data:
            if thesis["thesis_id"] == self.thesis_id:
                thesis["status"] = new_status
                self.fm.write_json("data/thesis.json", data)
                print(f"Thesis {self.thesis_id} updated to {new_status}")
                return
        print(f"Thesis {self.thesis_id} not found.")
    def defend(self):
        data = self.fm.read_json("data/thesis.json")
        for thesis in data:
            if thesis["thesis_id"] == self.thesis_id and thesis["status"] == "approved":
                defended = self.fm.read_json("data/defended.json")
                defended.append(thesis)
                self.fm.write_json("data/defended.json", defended)
                data.remove(thesis)
                self.fm.write_json("data/thesis.json", data)
                print(f"Thesis {self.thesis_id} moved to defended.json")
                return
        print(f"Thesis {self.thesis_id} is not approved or not found.")