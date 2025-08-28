import uuid

class Student:
    def __init__(self,name):
        self.id = str(uuid.uuid4())[:8]
        self.name = name
        self.subjects ={}
    
    def add_subject(self, subject, score):
        self.subjects[subject] = score
    
    def calculate_average(self):
        if not self.subjects:
            return 0
        return sum(self.subjects.values()) / len(self.subjects)
    def get_grade(self):
        avg = self.calculate_average()
        if avg >= 90:
            return 'A'
        elif avg >= 75:
            return 'B'
        elif avg >= 50:
            return 'C'
        else:
            return 'Fail'
    def to_dict(self):
        return{
            'id': self.id,
            'name': self.name,
            'subjects': self.subjects
        }
    
    @staticmethod
    def from_dict(data):
        student = Student(data['name'])
        student.id = data['id']
        student.subjects = data['subjects']
        return student