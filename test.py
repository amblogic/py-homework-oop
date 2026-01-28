import unittest

from classes.students import Student
from classes.tutors import Lecturer, Mentor, Reviewer


class TestHwOop(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.lecturer1 = Lecturer("Ксавелий", "Грушин")
        cls.lecturer2 = Lecturer("Сергей", "Лукьяненко")
        cls.reviewer = Reviewer("Пётр", "Петров")
        cls.student1 = Student("Теркин", "Василий", "М")
        cls.student2 = Student("Линь", "Петр", "М")

    def test_1_is_mentor_instance(self):
        self.assertIsInstance(
            self.lecturer2, Mentor, msg="Object should be an Mentor"
        )
        self.assertIsInstance(
            self.reviewer, Mentor, msg="Object should be an Mentor"
        )

    def test_2_inherit_parent_atribute(self):
        self.assertEqual(self.lecturer1.courses_attached, [])
        self.assertEqual(self.reviewer.courses_attached, [])

    def test_3_rating_lectors(self):
        self.student1.courses_in_progress += ["Python", "Java"]
        self.student2.courses_in_progress += ["Python", "C++"]

        self.lecturer1.courses_attached += ["Python", "C++"]
        self.lecturer2.courses_attached += ["Python", "Java"]

        self.reviewer.courses_attached += ["Python", "C++", "Java"]
        # Проверим, что оценка лекторам проставляется. Должно вернуть None
        self.assertIsNone(
            self.student1.rate_lecture(self.lecturer2, "Python", 7)
        )
        self.assertIsNone(
            self.student1.rate_lecture(self.lecturer2, "Java", 7)
        )
        self.assertIsNone(
            self.student1.rate_lecture(self.lecturer2, "Java", 5)
        )
        self.assertIsNone(
            self.student2.rate_lecture(self.lecturer1, "Python", 2)
        )
        self.assertIsNone(
            self.student2.rate_lecture(self.lecturer1, "Python", 7)
        )
        self.assertIsNone(
            self.student2.rate_lecture(self.lecturer1, "C++", 9)
        )
     
        # Проверим что в случае ошибки типа вернет TypeError
        with self.assertRaises(TypeError):
            self.student1.rate_lecture(self.reviewer, "Python", 7)

    def test_4_rating_students(self):

        # Проверим, что оценка студентам проставляется. Должно вернуть None
        self.assertIsNone(
            self.reviewer.rate_hw(self.student1, "Python", 2)
        )
        self.assertIsNone(
            self.reviewer.rate_hw(self.student1, "Python", 4)
        )
        self.assertIsNone(
            self.reviewer.rate_hw(self.student1, "Java", 8)
        )
        self.assertIsNone(
            self.reviewer.rate_hw(self.student2, "Python", 8)
        )
        self.assertIsNone(
            self.reviewer.rate_hw(self.student2, "Python", 9)
        )
        self.assertIsNone(
            self.reviewer.rate_hw(self.student2, "C++", 5)
        )
        # Проверим что в случае ошибки типа вернет TypeError
        with self.assertRaises(TypeError):
            self.reviewer.rate_hw(self.lecturer2, "C++", 5)

    def test_5_comparison_objects(self):
        # Проверим, сравнение студентов. Должно вернуть Less
        self.assertLess(self.student1,self.student2)
        # Проверим, сравнение студентов. Должно вернуть Greater
        self.assertGreater(self.student2,self.student1)
        # Проверим, сравнение лекторов. Должно вернуть Less
        self.assertLess(self.lecturer2,self.lecturer1)
        # Проверим, сравнение лекторов. Должно вернуть Greater
        self.assertGreater(self.lecturer1,self.lecturer2)

    def test_6_str_method(self):
        # Проверим, приведение к типу str
        self.assertRegex(str(self.student1), r"Фамилия:", msg="The expected output was not match task description")
        self.assertRegex(str(self.lecturer1), r"Фамилия:", msg="The expected output was not match task description")
        self.assertRegex(str(self.reviewer), r"Фамилия:", msg="The expected output was not match task description")




if __name__ == "__main__":
    unittest.main()
