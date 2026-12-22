def calculate_average(scores):
    return sum(scores) / len(scores) if scores else 0.0

def get_highest_score(scores):
    return max(scores)

def get_lowest_score(scores):
    return min(scores)

def process_students(student_list):
    print("Students:")
    for student in student_list:
        print(student)
    print(f"Total Students: {len(student_list)}")

def register_students(*students):
    print("Registered Students:")
    for student in students:
        print(student)
    print(f"Total: {len(students)}")