SUBJECTS = ("Maths", "Science", "English", "Cloud", "Chemistry")
students = []
student_ids = set()


def calculate_result(marks):
    percentage = sum(marks.values()) / len(SUBJECTS)
    if min(marks.values()) >= 40:
        result = "Pass"
    else:
        result = "Fail"
    return percentage, result

def get_marks(subject):
    while True:
        try:
            mark = float(input(subject + "marks: "))
        except ValueError:
            print("Please enter a number")
            continue

        if 0 <= marks <= 100:
            return mark 
        print("Marks must be between 0 and 100")

def add_student():
    sid = input("Enter student ID: ")
    if sid in student_ids:
        print("ID already exists")
        return

    name = input("Enter name: ")
    age = int(input("Enter age: "))

    marks = {}
    for subject in SUBJECTS:
        marks[subject] = get_marks(subject)

    percentage, result = calculate_result(marks)

    student = {"id": sid, "name": name, "age": age, "marks": marks,
               "percentage": percentage, "result": result}
    students.append(student)
    student_ids.add(sid)
    print("Student added")


def find_student(sid):
    for s in students:
        if s["id"] == sid:
            return s
    return None


def show_student(s):
    print(s["id"], s["name"], s["age"], round(s["percentage"], 2), s["result"])


def show_all():
    if not students:
        print("No students yet")
    for s in students:
        show_student(s)


def search_student():
    s = find_student(input("Enter ID: "))
    if s:
        show_student(s)
    else:
        print("Student not found")


def delete_student():
    s = find_student(input("Enter ID to delete: "))
    if s:
        students.remove(s)
        student_ids.remove(s["id"])
        print("Student deleted")
    else:
        print("Student not found")


def update_marks():
    s = find_student(input("Enter ID to update: "))
    if not s:
        print("Student not found")
        return

    for subject in SUBJECTS:
        s["marks"][subject] = get_marks(subject)

    s["percentage"], s["result"] = calculate_result(s["marks"])
    print("Marks updated")


while True:
    print("\n1.Add 2.Show all 3.Search 4.Delete 5.Update 6.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        show_all()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        update_marks()
    elif choice == "6":
        print("Thanks for using this tool")
        break
    else:
        print("Invalid choice")