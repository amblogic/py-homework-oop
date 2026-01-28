# Class for object Student


class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        """Оценка за лекцию для лектора.

        Проставляет студент, который проходит курс в данный момент.

        Args:
            lecturer (Lecturer): объект класса Lecturer.
            course (str): Название курса.
            grade (int): Оценка от 1 до 10.

        Raises:
            ValueError,TypeError: Если параметры некорректны.
        """
        #  Проверим что в аргументах переданы нужные типы
        if not isinstance(grade, int) or grade not in range(1, 10):
            raise ValueError(
                "Оценка (grade) должна быть целым числом от 1 до 10"
            )
        from classes.tutors import Lecturer

        if not isinstance(lecturer, Lecturer):
            raise TypeError("Аргумент (lecturer) должен быть типом Lecturer")

        #  Сначала проверим что в аргументе передан нужный класс
        #  а затем что студент проходит в данный момент переданный курс
        if (
            isinstance(lecturer, Lecturer)
            and course in lecturer.courses_attached
        ):
            #  Проверим что студент может оценивать переданную лекцию
            #  т.к. слушает эти лекции
            if course in self.courses_in_progress:
                if course in lecturer.grades:
                    lecturer.grades[course] += [grade]
                else:
                    lecturer.grades[course] = [grade]
            else:
                print(
                    f"Ошибка. Студент {self.name} {self.surname}"
                    f" не проходит курс {course} в настоящий момент"
                )
        else:
            print(
                f"Ошибка. Лектор {lecturer.name} {lecturer.surname}"
                f" не читает курс {course} в данный момент"
            )

    def __average_grade(self, course=False):
        """Средняя оценка за домашние задания .

        Если передан курс - считает среднюю оценку за курс.
        Если курс не передан то средняя по всем курсам

        Args:
            course (str, optional): Название курса.

        Return:
            grade: Оценка. в округлении до десятых
        """
        average_grades = []
        for course_title, course_grades in self.grades.items():
            #  Если передан курс, то отсеиваем остальные курсы
            if course and not course == course_title:
                continue
            average_grades += [
                (
                    sum(course_grades) / len(course_grades)
                    if len(course_grades) > 0
                    else 0
                )
            ]

        #  Вернем среднюю оценку в округлении до десятых
        return (
            round(sum(average_grades) / len(average_grades), 1)
            if len(average_grades) > 0
            else 0
        )

    def show_grades(self, course):
        """Показать текущие оценки по курсу в виде списка."""
        if course in self.grades:
            print(
                f"Оценки студента {self.name} {self.surname}"
                f" за лекции по курсу {course}: {self.grades[course]}"
            )
        else:
            print(
                f"У студента {self.name} {self.surname}"
                f" нет оценок за курс {course} в данный момент"
            )

    def __str__(self):
        return (
            f"Имя: {self.name}\nФамилия: {self.surname}\n"
            f"Средняя оценка за домашние задания: {self.__average_grade()}\n"
            f"Курсы в процессе изучения: {', '.join(self.courses_in_progress)}\n"
            f"Завершенные курсы: {', '.join(self.finished_courses) if len(self.finished_courses) > 0 else 'Нет'}"
        )

    def __eq__(self, other):
        if isinstance(other, self.__class__):
            return self.__average_grade() == other.__average_grade()
        return False

    def __gt__(self, other):
        if isinstance(other, self.__class__):
            return self.__average_grade() > other.__average_grade()
        return False

    def __le__(self, other):
        if isinstance(other, self.__class__):
            return self.__average_grade() < other.__average_grade()
        return False
