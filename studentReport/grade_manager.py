import json
from studentReport.student import Student

class GradeManager:
    def __init__(self):
        self.students = []

    def add_student(self, name, subjects_dict):
        student = Student(name)
        for subject, score in subjects_dict.items():
            student.add_subject(subject, score)
        self.students.append(student)

    def update_scores(self, student_id, subject, score):
        student = self.find_student_by_id(student_id)
        if student:
            student.add_subject(subject, score)

    def view_report(self, student_id):
        student = self.find_student_by_id(student_id)
        if student:
            print(f"\nReport for {student.name} (ID: {student.id})")
            for subj, score in student.subjects.items():
                print(f"{subj}: {score}")
            print(f"Average: {student.calculate_average():.2f}")
            print(f"Grade: {student.get_grade()}")
        else:
            print("\nStudent not found")

    def delete_student(self, student_id):
        self.students = [s for s in self.students if s.id != student_id]

    def save_to_file(self, filename="grades.json"):
        with open(filename, 'w') as f:
            json.dump([s.to_dict() for s in self.students], f, indent=2)

    def load_from_file(self, filename="grades.json"):
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
                self.students = [Student.from_dict(d) for d in data]
        except FileNotFoundError:
            print("No saved data found.")

    def find_student_by_id(self, student_id):
        return next((s for s in self.students if s.id == student_id), None)