class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
    
class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Петр', 'Петров')

print(isinstance(lecturer, Mentor))
print(isinstance(reviewer, Mentor))

print(lecturer.courses_attached)
print(reviewer.courses_attached)