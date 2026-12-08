
# OOP with lists

students = []


def add():
    while True:
        name = input("Enter student name: ")
        student_id = int(input("Enter student ID: "))
        age = int(input("Enter age: "))
        marks = float(input("Enter marks: "))

        student = Student(name, age, student_id, marks)
        students.append(student)

        ch = input("Add another student (Y/N): ")
        if ch.lower() != "y":
            break

    print("\n--- Student Records ---")
    view()


def view():
    for student in students:
        print(student.details())
        print("-----------------------")


def Search(search_id):
    found = False

    for student in students:
        if student.id == search_id:
            print(student.details())
            found = True
            break

    if not found:
        print("Student not found")


def update_student_marks(search_id, new_marks):
    found = False

    for student in students:
        if student.id == search_id:
            student.update_marks(new_marks)
            found = True
            break

    if not found:
        print("Student not found")


class Student:
    def __init__(self, name, age, id, marks):
        self.name = name
        self.age = age
        self.id = id
        self.marks = marks

    def details(self):
        return (
            f"Name: {self.name}, Age: {self.age}, "
            f"ID: {self.id}, Marks: {self.marks}, "
            f"Grade: {self.get_grade()}"
        )

    def update_marks(self, new_marks):
        if 0 <= new_marks <= 100:
            self.marks = new_marks
            print("Marks updated successfully")
        else:
            print("Invalid marks. Enter a value between 0 and 100.")

    def get_grade(self):
        if 90 <= self.marks <= 100:
            return "A"
        elif 80 <= self.marks < 90:
            return "B"
        elif 70 <= self.marks < 80:
            return "C"
        elif 60 <= self.marks < 70:
            return "D"
        elif 0 <= self.marks < 60:
            return "F"
        else:
            return "Invalid marks"


# Program execution

add()

print("\n--- Search Student ---")
Search(12)

print("\n--- Update Student Marks ---")
update_student_marks(12, 45)

print("\n--- Updated Records ---")
view()
