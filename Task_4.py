class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def add_course(self, course_name):
        self.courses_in_progress.append(course_name)

    def finish_course(self, course_name):
        if course_name in self.courses_in_progress:
            self.finished_courses.append(course_name)
            self.courses_in_progress.remove(course_name)

    def average_grade(self):
        all_grades = [grade for grades_list in self.grades.values() for grade in grades_list]
        return sum(all_grades) / len(all_grades) if len(all_grades) > 0 else None

    def rate_lecture(self, lecturer, course, grade):
        if (
                isinstance(lecturer, Lecturer)
                and course in self.courses_in_progress
                and course in lecturer.courses_attached
                and 1 <= grade <= 10
        ):
            if course in lecturer.grades:
                lecturer.grades[course].append(grade)
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        avg_grade = self.average_grade()
        courses_studying = ', '.join(self.courses_in_progress)
        finished_courses = ', '.join(self.finished_courses)
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за домашние задания: {avg_grade:.1f}\nКурсы в процессе изучения: {courses_studying}\nЗавершенные курсы: {finished_courses}"

    def __lt__(self, other):
        return self.average_grade() < other.average_grade()

    def __gt__(self, other):
        return self.average_grade() > other.average_grade()

    def __eq__(self, other):
        return self.average_grade() == other.average_grade()

    def __le__(self, other):
        return self.average_grade() <= other.average_grade()

    def __ge__(self, other):
        return self.average_grade() >= other.average_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self):
        all_grades = [grade for grades_list in self.grades.values() for grade in grades_list]
        return sum(all_grades) / len(all_grades) if len(all_grades) > 0 else None

    def __str__(self):
        avg_grade = self.average_grade()
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {avg_grade:.1f}"

    def __lt__(self, other):
        return self.average_grade() < other.average_grade()

    def __gt__(self, other):
        return self.average_grade() > other.average_grade()

    def __eq__(self, other):
        return self.average_grade() == other.average_grade()

    def __le__(self, other):
        return self.average_grade() <= other.average_grade()

    def __ge__(self, other):
        return self.average_grade() >= other.average_grade()


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course].append(grade)
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


# Средняя оценка студентов по курсу
def calculate_average_students_grade(students, course):
    total_sum = 0
    count = 0
    for student in students:
        if course in student.grades:
            total_sum += sum(student.grades[course])
            count += len(student.grades[course])
    return total_sum / count if count > 0 else None

# Средняя оценка лекторов по курсу
def calculate_average_lecturers_grade(lecturers, course):
    total_sum = 0
    count = 0
    for lecturer in lecturers:
        if course in lecturer.grades:
            total_sum += sum(lecturer.grades[course])
            count += len(lecturer.grades[course])
    return total_sum / count if count > 0 else None

# Экземпляры студентов
student1 = Student("Alice", "Smith", "Female")
student2 = Student("Bob", "Johnson", "Male")

# Добавляем курсы студентам
student1.add_course("Python")
student1.add_course("JavaScript")
student2.add_course("Python")
student2.add_course("C++")

# Завершаем курсы (например, Alice закончила JavaScript)
student1.finish_course("JavaScript")

# Заносим оценки студентам
student1.grades["Python"] = [9.5, 9.7, 10]
student2.grades["Python"] = [8.8, 9.2, 9.5]

# Экземпляры лекторов
lecturer1 = Lecturer("Mike", "Brown")
lecturer2 = Lecturer("Emma", "Williams")

# Прикрепляем курсы к лекторам
lecturer1.courses_attached.extend(["Python", "Java"])
lecturer2.courses_attached.extend(["Python", "C++"])

# Добавляем оценки за лекции
lecturer1.grades["Python"] = [9.8, 9.9, 10]
lecturer2.grades["Python"] = [9.5, 9.6, 9.7]

# Экземпляры проверяющих
reviewer1 = Reviewer("Tom", "Jones")
reviewer2 = Reviewer("Anna", "Taylor")

# Прикрепляем курсы к проверяющим
reviewer1.courses_attached.extend(["Python", "JavaScript"])
reviewer2.courses_attached.extend(["Python", "C++"])

# Ставим оценки за домашнюю работу
reviewer1.rate_hw(student1, "Python", 9.5)
reviewer1.rate_hw(student2, "Python", 9.2)

# === ПРОТЕСТИРОВАТЬ РАБОТУ ОБЪЕКТОВ ===
print(reviewer1)
print("\n")
print(lecturer1)
print("\n")
print(student1)
print("\n")
print(student2)

# === СПИСКИ ДЛЯ РАСЧЁТА ===
students = [student1, student2]
lecturers = [lecturer1, lecturer2]

# === ВЫВОДИТЬ СРЕДНИЕ ОЦЕНКИ ===
average_students_python = calculate_average_students_grade(students, "Python")
print(f"Средняя оценка студентов по курсу \"Python\": {average_students_python}")

average_lecturers_python = calculate_average_lecturers_grade(lecturers, "Python")
print(f"Средняя оценка лекторов по курсу \"Python\": {average_lecturers_python}")