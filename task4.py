class Student:
    def __init__(self, name, course):
        self.name = name
        self.course = course
        self.hmw_grades = []

    def add_hmw_grades(self, grade):
        self.hmw_grades.append(grade)

    def get_average_hmw(self):
        if not self.hmw_grades:
            return 0
        return sum(self.hmw_grades)/len(self.hmw_grades)

class Lecturer:
    def __init__(self, name, course):
        self.name = name
        self.course = course
        self.lecture_grades = []

    def add_lecture_grade(self, grade):
        self.lecture_grades.append(grade)

    def get_average_lecture(self):
        if not self.lecture_grades:
            return 0
        return sum(self.lecture_grades) / len(self.lecture_grades)


student1 = Student("Ольга Алехина", "Python")
student2  = Student("Ruby Eman", "Python")

lecturer1 = Lecturer("Иван Иванов", "Python")
lecturer2 = Lecturer( "Петр Петров", "Python")

student1.add_hmw_grades(9)
student1.add_hmw_grades(8)
student2.add_hmw_grades(8)
student2.add_hmw_grades(5)

print(f"Средняя оценка студента {student1.name}: {student1.get_average_hmw()}")
print(f"Средняя оценка студента {student2.name}: {student2.get_average_hmw()}")


lecturer1.add_lecture_grade(10)
lecturer1.add_lecture_grade(9)
lecturer2.add_lecture_grade(9)
lecturer2.add_lecture_grade(8)


print(f"Средняя оценка лектора {lecturer1.name}: {lecturer1.get_average_lecture()}")
print(f"Cредняя оценка лектора {lecturer2.name}: {lecturer2.get_average_lecture()}")


def avg_grade_course(students_list, course_name):
    all_grades = []
    for student in students_list:
        if student.course == course_name:
            all_grades.extend(student.hmw_grades)

    if not all_grades:
        return 0
    return sum(all_grades) / len(all_grades)

def avg_grade_lecture(lecturers_list, course_name):
    all_grades = []
    for lecturer in lecturers_list:
        if lecturer.course ==course_name:
            all_grades.extend(lecturer.lecture_grades)

    if not all_grades:
        return 0
    return sum(all_grades) / len(all_grades)

students = [student1, student2]
lecturers = [lecturer1, lecturer2]

avg_hmw = avg_grade_course(students, "Python")
avg_lec = avg_grade_lecture(lecturers, "Python")

print(f"Средняя оценка по всем студентам: {avg_hmw:.2f}")
print(f"Средняя оценка по всем лекторам: {avg_lec:.2f}")