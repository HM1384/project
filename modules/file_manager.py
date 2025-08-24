import json
import os

class FileManager:
    def __init__(self):
        pass
    def create_file(self, file_path, default=[]):
        if not os.path.exists(file_path):
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(default, f, ensure_ascii=False, indent=4)
            print(f"File created: {file_path}")
        else:
            print(f"File already exists: {file_path}")
    def read_json(self, file_path):
        if not os.path.exists(file_path):
            return []
        with open(file_path, 'r', encoding='utf-8') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    def write_json(self, file_path, data):
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def append_record(self, file_path, record, key=None):
        data = self.read_json(file_path)
        if key:
            for item in data:
                if item.get(key) == record.get(key):
                    print(f"Record with {key}={record.get(key)} already exists")
                    return
        data.append(record)
        self.write_json(file_path, data)
        print(f"New record added in {file_path}")
