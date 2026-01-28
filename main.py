# This is a sample Python script.
from classes.students import Student
from classes.tutors import Lecturer, Mentor, Reviewer


def average_course_grade(list, course):
    """Средняя оценка по курсу для студентов и лекторов.

    Args:
        list (list): Список объектов типа Lecturer или Student.
        course (str): Название курса.

    Return:
        grade: Оценка. в числовом формате.
    """

    average_grades = []
    for item in list:
        if not isinstance(item, Student) and not isinstance(item, Lecturer):
            raise TypeError(
                "Список (list) должен содержать типы Student или Lecturer"
            )
        #  Если есть оценки по курсу, то считаем их
        if course in item.grades:
            average_grades += [
                (
                    sum(item.grades.get(course)) / len(item.grades.get(course))
                    if len(item.grades.get(course)) > 0
                    else 0
                )
            ]
    #  Вернем среднюю оценку
    return (
        round(sum(average_grades) / len(average_grades), 1)
        if len(average_grades) > 0
        else 0
    )


lecturer1 = Lecturer("Ксавелий", "Грушин")
lecturer2 = Lecturer("Сергей", "Лукьяненко")
reviewer = Reviewer("Пётр", "Петров")
student1 = Student("Теркин", "Василий", "М")
student2 = Student("Линь", "Петр", "М")

student1.courses_in_progress += ["Python", "Java"]
student2.courses_in_progress += ["Python", "C++"]

lecturer1.courses_attached += ["Python", "C++"]
lecturer2.courses_attached += ["Python", "Java"]

reviewer.courses_attached += ["Python", "C++", "Java"]

student1.rate_lecture(lecturer1, "Python", 7)
student1.rate_lecture(lecturer1, "Python", 8)
student1.rate_lecture(lecturer1, "Python", 8)
student1.rate_lecture(lecturer2, "Java", 8)
student1.rate_lecture(lecturer1, "С++", 8)
student1.rate_lecture(lecturer2, "Python", 6)
student1.rate_lecture(lecturer1, "C++", 6)

reviewer.rate_hw(student1, "Python", 2)
reviewer.rate_hw(student1, "Python", 4)
reviewer.rate_hw(student1, "Java", 7)
reviewer.rate_hw(student1, "Java", 9)
reviewer.rate_hw(student1, "Python", 8)
reviewer.rate_hw(student2, "Python", 8)
reviewer.rate_hw(student2, "Python", 6)
reviewer.rate_hw(student1, "C++", 5)
print("Вывод объекта reviewer через str:")
print(reviewer)
print("Вывод объекта lecturer через str:")
print(lecturer1)
print("Вывод объекта student через str:")
print(student1)
# student1.show_grades("Java")
# student2.show_grades("Python")
print("Проверка lecturer1 на Mentor:", isinstance(lecturer1, Mentor))
print("Проверка reviewer на Mentor:", isinstance(reviewer, Mentor))
print("Сравнение student1 и student2:", student1 > student2)
# print(student2)
# print(student1)
print(
    "Средняя оценка ДЗ у студентов по курсу Python:",
    average_course_grade([student1, student2], "Python"),
)
print(
    "Средняя оценка Лекций у лекторов по курсу Python:",
    average_course_grade([lecturer1, lecturer2], "Python"),
)
