
students = []
student_ids = set()

while True :
    sid = input("Enter student ID: ")
    if sid in student_ids:
        print("ID already exists")
        continue

    name = input("Enter Student Name: ")
    age = int(input("Enter age: "))
    maths = float(input("Maths marks: "))
    science = float(input("Science marks: "))
    english = float(input("English marks:"))
    cloud = float(input("Cloud Marks:"))
    chemistry = float(input("Chemistry Marks:"))
    


    Total = maths + science + english + cloud + chemistry
    Percentage = (Total/500) * 100

    if (maths >= 40) and (science >= 40) and (english >= 40) and (cloud >=40) and (chemistry >=40):

        result = "Pass"
    else: 
        result = "Fail"

    student = {"id":sid, "name":name, "age":age, "percentage":Percentage, "result":result}
    students.append(student)
    student_ids.add(sid)


    print(f"Name: {name}")
    print(f"Age :  {age}")
    print(f"Total: {Total}")
    print(f"Percentage: {Percentage:.2f}%")
    print(f"Result: {result}")
    



    again = input("Register another student? (yes/no): ")
    if again.lower() != "yes":
        break

for s in students:
    print(s["id"], s["name"], s["percentage"], s["result"])

search = input("Enter ID to search: ")
for s in students:
    if s["id"] == search:
        print("Found:", s["name"], s["result"])
        break
else:
    print("Student not found")
    

