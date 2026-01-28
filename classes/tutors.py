# Class for object Mentor


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def __str__(self):

        return (
            f"Имя: {self.name}\nФамилия: {self.surname}\n"
            f"Средняя оценка за лекции: {self.__average_grade()}"
        )

    def __average_grade(self, course=False):
        """Средняя оценка за лекции от студентов.

        Если передан курс - считает среднюю оценку за курс.
        Если курс не передан то средняя по всем курсам

        Args:
            course (str, optional): Название курса.

        Return:
            grade: Оценка. в числовом формате.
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

        #  Вернем среднюю оценку
        return (
            round(sum(average_grades) / len(average_grades), 1)
            if len(average_grades) > 0
            else 0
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


class Reviewer(Mentor):

    def rate_hw(self, student, course, grade):
        """Оценка за домашнее задание студента.

        Проставляет Ревьювер, который привязан к курсу в данный момент.

        Args:
            student (Student): объект класса Student.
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
        from classes.students import Student

        if not isinstance(student, Student):
            raise TypeError("Аргумент (student) должен быть типом Student")

        #  Проверим что ментор может оценивать переданный курс
        if course in self.courses_attached:
            #  Проверим что студент проходит в данный момент переданный курс
            if course in student.courses_in_progress:
                if course in student.grades:
                    student.grades[course] += [grade]
                else:
                    student.grades[course] = [grade]
            else:
                print(
                    f"Ошибка. Студент {student.name} {student.surname}"
                    f" не проходит курс {course} в настоящий момент"
                )
        else:
            print(
                f"Ошибка. Ревьювер {self.name} {self.surname}"
                f" не привязан к курсу {course}"
            )

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"
