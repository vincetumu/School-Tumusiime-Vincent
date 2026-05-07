from person import Person 


class Student(Person):
    def __init__(self, name, age, grade, student_id):
        super().__init__(name, age)  
        self.grade = grade           
        self.student_id = student_id 
        self._courses = []           

    def introduce(self):
        courses = ", ".join(self._courses) if self._courses else "No courses yet"
        print(f"Hi, I am {self.name} (ID: {self.student_id}). "
              f"My grade is {self.grade}. Courses: {courses}.")

    def study(self):
        print(f"{self.name} is studying hard!")

    def enrol(self, course):
        self._courses.append(course)
        print(f"{self.name} has been enrolled in {course}.")

    def is_passing(self):
        return self.grade >= 50

    def get_grade_letter(self):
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
