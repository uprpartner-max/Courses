from functools import total_ordering

def get_all_grades_for_course(students, course_name):
    all_grades = []
    for student in students:
        if hasattr(student, 'grades') and course_name in student.grades:
            all_grades.extend(student.grades[course_name])
    return all_grades

def average_grade_for_course(students, course_name):
    all_grades = get_all_grades_for_course(students, course_name)
    return sum(all_grades) / len(all_grades) if all_grades else 0

def get_all_grades_for_lecturers(lecturers, course_name):
    all_lec_grades = []
    for lecture in lecturers:
        if hasattr(lecture, 'grades') and course_name in lecture.grades:
            all_lec_grades.extend(lecture.grades[course_name])
    return all_lec_grades

def average_grade_for_lecturers(lecturers, course_name):
    all_lec_grades = get_all_grades_for_lecturers(lecturers, course_name)
    return sum(all_lec_grades) / len(all_lec_grades) if all_lec_grades else 0




@total_ordering
class Student:
    def __init__(self, name, surname, gender, course):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
        self.course = course
        self.hmw_grades = []


    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            return 'Ошибка'

        if course not in self.courses_in_progress:
            return 'Ошибка'

        if course not in lecturer.courses_attached:
            return 'Ошибка'

        lecturer.grades.setdefault(course, []).append(grade)
        return None

    def __str__(self):
        hmw_grade = 0
        total_grades = 0
        for grades_list in self.grades.values():
            total_grades += sum(grades_list)
            hmw_grade += len(grades_list)

        hmw_grade = total_grades / hmw_grade if hmw_grade > 0 else 0
        courses_in_progress_str = ', '.join(self.courses_in_progress) if self.courses_in_progress else 'Нет'
        finished_courses_str = ', '.join(self.finished_courses) if self.finished_courses else 'Нет'

        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {hmw_grade:.1f}\n"
                f"Курсы в процессе изучения: {courses_in_progress_str}\n"
                f"Завершенные курсы: {finished_courses_str}\n")

    def add_hmw_grades(self, grade):
        self.hmw_grades.append(grade)

    def get_average_hmw(self):
        if not self.hmw_grades:
            return 0
        return sum(self.hmw_grades)/len(self.hmw_grades)



    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_hmw() == other.get_average_hmw()

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.get_average_hmw() < other.get_average_hmw()



class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

@total_ordering
class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}
        self.lecture_grades = []
       

    def __str__(self):
        lec_grade = 0
        total_grades = 0
        for grades_list in self.grades.values():
            total_grades += sum(grades_list)
            lec_grade += len(grades_list)

        lec_grade = total_grades / lec_grade if lec_grade > 0 else 0

        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {lec_grade:.1f}")

    def add_lecture_grade(self, grade):
        self.lecture_grades.append(grade)

    def get_average_lecture(self):
        if not self.lecture_grades:
            return 0
        return sum(self.lecture_grades) / len(self.lecture_grades)

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_lecture() == other.get_average_lecture()




    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.get_average_lecture() < other.get_average_lecture()


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"

lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer( 'Семен', 'Семенов')
reviewer = Reviewer('Петр', 'Петров')

student1 = Student('Ольга', 'Алехина', 'ж', "Python")
student2  = Student('Ruby', 'Eman', 'ж',  'Python')

student1.courses_in_progress += ['Python', 'Java']
lecturer1.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']

print((student1.rate_lecture(lecturer1, 'Python', 7)))
print((student1.rate_lecture(lecturer1, 'Java', 8)))
print(student2.rate_lecture(lecturer1, 'С++', 8))

print((student2.rate_lecture(lecturer2, 'Python', 6)))
print((student2.rate_lecture(lecturer2, 'Java', 6)))
print(student1.rate_lecture(lecturer2, 'С++', 4))


print((student2.rate_lecture(reviewer, 'Python', 6)))
print(lecturer1.grades)

student1.finished_courses = ['Введение в программирование']
student1.grades = {'Python': [9, 10], 'Git': [8, 9]}
lecturer1.grades = {'Python': [9, 10], 'C++': [8, 9]}

student2.finished_courses = ['Введение в программирование']
student2.grades = {'Python': [9, 9], 'Git': [8, 8]}
lecturer2.grades = {'Python': [9, 7], 'C++': [8, 7]}


print(reviewer)
print()
print(lecturer1)
print(lecturer2)
print()
print(student1)
print(student2)

if student1 > student2:
    print("Студент 1 лучше студента 2")
if lecturer1 < lecturer2:
    print("Лектор 1 хуже лектора 2")

students = [student1, student2]
avg_python = average_grade_for_course(students, 'Python')
print()
print(f'Средний балл всех студентов по домашним заданиям по курсу Python: {avg_python:.2f}')

lecturers = [lecturer1, lecturer2]
avg_python = average_grade_for_course(lecturers, 'Python')
print()
print(f'Средний балл всех всех лекторов  по курсу Python: {avg_python:.2f}')
print()

student1.add_hmw_grades(9)
student1.add_hmw_grades(10)
student2.add_hmw_grades(8)
student2.add_hmw_grades(7)


avg1 = student1.get_average_hmw()
avg2 = student2.get_average_hmw()

if avg1 > avg2:
    print(f"Оценка {student1.name} выше  оценки {student2.name}")
elif avg1 < avg2:
    print(f"Оценка {student1.name} ниже  оценки {student2.name}")
else:
    print("Оценки одинаковые")

print()

lecturer1.add_lecture_grade(9)
lecturer1.add_lecture_grade(7)
lecturer2.add_lecture_grade(7)
lecturer2.add_lecture_grade(9)

lec1 = lecturer1.get_average_lecture()
lec2 = lecturer1.get_average_lecture()

if lec1 > lec2:
    print(f"Оценка {lecturer1.name} выше  оценки {lecturer2.name}")
elif lec1 < lec2:
    print(f"Оценка {lecturer1.name} ниже  оценки {lecturer2.name}")
else:
    print("Оценки лекторов одинаковые")