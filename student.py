students = []

def add_student(name, mark):
    students.append({"name": name, "mark": mark})

def show_students():
    for s in students:
        print(s["name"], "-", s["mark"])

def average_mark():
    return sum(s["mark"] for s in students) / len(students)

def count_students():
    return len(students)

def highest_mark():
    return max(s["mark"] for s in students)
