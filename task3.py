
class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}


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
                f"Завершенные курсы: {finished_courses_str}")



class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def __str__(self):
        hmw_grade = 0
        total_grades = 0
        for grades_list in self.grades.values():
            total_grades += sum(grades_list)
            hmw_grade += len(grades_list)

        hmw_grade = total_grades / hmw_grade if hmw_grade > 0 else 0

        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {hmw_grade:.1f}")



class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


some_reviewer = Reviewer('Some', 'Buddy')
some_lecturer = Lecturer('Some', 'Buddy')
some_student = Student('Ruby', 'Eman', 'Ж')


some_student.courses_in_progress = ['Python', 'Git']
some_student.finished_courses = ['Введение в программирование']
some_student.grades = {'Python': [9, 10], 'Git': [8, 9]}

some_lecturer.grades = {'Python': [9, 10], 'C++': [8, 9]}


print(some_reviewer)
print()
print(some_lecturer)
print()
print(some_student)
