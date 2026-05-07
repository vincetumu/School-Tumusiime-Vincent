from person import Person
from student import Student
from staff import Staff


class School:
    def __init__(self, name, location):
        self.name = name
        self.location = location
        self._people = [] 

    def add_person(self, person):
        if isinstance(person, Person):
            self._people.append(person)
        else:
            print("Error: Only Person objects can be added to the school.")

    def remove_person(self, name):
        for person in self._people:
            if person.name == name:
                self._people.remove(person)
                print(f"{name} has been removed from {self.name}.")
                return
        print(f"No person named '{name}' found.")

    def list_all(self):
        print(f"\n--- All People at {self.name} ---")
        if not self._people:
            print("No people registered yet.")
        for person in self._people:
            person.introduce()
        print("-----------------------------------\n")

    def list_students(self):
        print(f"\n--- Students at {self.name} ---")
        students = [p for p in self._people if isinstance(p, Student)]
        if not students:
            print("No students registered.")
        for student in students:
            print(f"  {student}")
        print()

    def list_staff(self):
        print(f"\n--- Staff at {self.name} ---")
        staff_members = [p for p in self._people if isinstance(p, Staff)]
        if not staff_members:
            print("No staff registered.")
        for member in staff_members:
            print(f"  {member}")
        print()

    def search_by_name(self, name):
        for person in self._people:
            if person.name == name:
                return person
        return None

    def search_by_role(self, role):
        return [p for p in self._people if isinstance(p, Staff) and p.role == role]

    def count_students(self):
        return sum(1 for p in self._people if isinstance(p, Student))

    def count_staff(self):
        return sum(1 for p in self._people if isinstance(p, Staff))

    def average_grade(self):
        students = [p for p in self._people if isinstance(p, Student)]
        if not students:
            return 0
        return sum(s.grade for s in students) / len(students)

    def top_student(self):
        students = [p for p in self._people if isinstance(p, Student)]
        if not students:
            return None
        return max(students, key=lambda s: s.grade)

    def failing_students(self):
        return [p for p in self._people if isinstance(p, Student) and p.grade < 50]

    def __len__(self):
        return len(self._people)

    def __str__(self):
        return (f"School(name={self.name}, "
                f"students={self.count_students()}, "
                f"staff={self.count_staff()})")
