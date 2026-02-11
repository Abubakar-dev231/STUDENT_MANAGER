class Student:
    def __init__(self, student_id, name, age):
        self.student_id = student_id
        self.name = name
        self.age = age

    def display(self):
        print(f"ID: {self.student_id}, Name: {self.name}, Age: {self.age}")


class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student_id, name, age):
        student = Student(student_id, name, age)
        self.students.append(student)
        print("Student added successfully.")

    def view_students(self):
        if not self.students:
            print("No students found.")
            return
        for student in self.students:
            student.display()

    def search_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                student.display()
                return
        print("Student not found.")

    def delete_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                self.students.remove(student)
                print("Student deleted successfully.")
                return
        print("Student not found.")


def main():
    manager = StudentManager()

    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            sid = input("Enter Student ID: ")
            name = input("Enter Name: ")
            age = input("Enter Age: ")
            manager.add_student(sid, name, age)

        elif choice == "2":
            manager.view_students()

        elif choice == "3":
            sid = input("Enter Student ID to search: ")
            manager.search_student(sid)

        elif choice == "4":
            sid = input("Enter Student ID to delete: ")
            manager.delete_student(sid)

        elif choice == "5":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
