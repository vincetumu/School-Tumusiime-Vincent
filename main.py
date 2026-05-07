from student import Student
from staff import Staff
from school import School


def main():
    #Creating school
    school = School("Vince Tech Academy", "Kampala")
    print(f"Welcome to {school.name}, located in {school.location}!\n")

    #3 student objects
    student1 = Student("Alice Nakamura", 18, 85, "STU001")
    student2 = Student("Brian Ssekandi", 20, 62, "STU002")
    student3 = Student("Cynthia Okoth", 19, 43, "STU003")

    #2 Staff objects
    staff1 = Staff("Tumusiime Vincent", 30, "Lecturer", "Technology")
    staff2 = Staff("Talemwa Steven", 45, "Principal", "Administration")

    #Adding them to school
    school.add_person(student1)
    school.add_person(student2)
    school.add_person(student3)
    school.add_person(staff1)
    school.add_person(staff2)

    #Enrolling students
    student1.enrol("Python Programming")
    student1.enrol("Mobile Development")
    student2.enrol("Database Design")
    student3.enrol("Python Programming")

    #Assigning tasks
    staff1.assign_task("Set Examinations")
    staff1.assign_task("Mark Examinations")
    staff2.assign_task("Review student performance report")

    #Calling school.list_all()
    school.list_all()

    #Calling school.list_students()
    school.list_students()

    #Calling school.list_staff()
    school.list_staff()

    #Printing school statistics — count, average, top student
    print("--- School Statistics ---")
    print(f"Total people   : {len(school)}")
    print(f"Total students : {school.count_students()}")
    print(f"Total staff    : {school.count_staff()}")
    print(f"Average grade  : {school.average_grade():.1f}%")
    top = school.top_student()
    if top:
        print(f"Top student    : {top.name} with {top.grade}% ({top.get_grade_letter()})")
    failing = school.failing_students()
    if failing:
        print(f"Failing students: {[s.name for s in failing]}")
    print()

    #Searching for a student by name and call study()
    found = school.search_by_name("Brian Ssekandi")
    if found:
        print(f"Found: {found}")
        found.study()
        print(f"Is Brian passing? {found.is_passing()}")
        print(f"Brian's grade letter: {found.get_grade_letter()}")
    print()

    #Completing a staff task and print pending_tasks()
    staff1.complete_task("Mark Examinations")
    staff1.pending_tasks()
    print()

    #Removing one person and print the new count
    school.remove_person("Cynthia Okoth")
    print(f"Total people after removal: {len(school)}")
    print()

    #Printing the school object using print(school)
    print(school)


if __name__ == '__main__':
    main()
