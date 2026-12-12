students = []

def add_student(name, mark):
    students.append({"name": name, "mark": mark})

def show_students():
    for s in students:
        print(s["name"], "-", s["mark"])
