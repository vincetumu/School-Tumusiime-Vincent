from person import Person  # correct — never from main


class Student(Person):
    """Child of Person — adds grade, student ID, and student-specific behaviour"""

    def __init__(self, name, age, grade, student_id):
        super().__init__(name, age)  # call parent FIRST
        self.grade = grade           # numeric grade e.g. 85
        self.student_id = student_id # e.g. STU001
        self._courses = []           # private, starts empty

    def introduce(self):
        """Override — shows name, ID, grade, and courses enrolled"""
        courses = ", ".join(self._courses) if self._courses else "No courses yet"
        print(f"Hi, I am {self.name} (ID: {self.student_id}). "
              f"My grade is {self.grade}. Courses: {courses}.")

    def study(self):
        """Prints that the student is studying"""
        print(f"{self.name} is studying hard!")

    def enrol(self, course):
        """Adds a course to the student's course list"""
        self._courses.append(course)
        print(f"{self.name} has been enrolled in {course}.")

    def is_passing(self):
        """Returns True if grade >= 50"""
        return self.grade >= 50

    def get_grade_letter(self):
        """Returns A, B, C, D, or F based on numeric grade"""
        if self.grade >= 80:
            return "A"
        elif self.grade >= 70:
            return "B"
        elif self.grade >= 60:
            return "C"
        elif self.grade >= 50:
            return "D"
        else:
            return "F"

    def __str__(self):
        return f"Student(name={self.name}, grade={self.grade}, id={self.student_id})"
