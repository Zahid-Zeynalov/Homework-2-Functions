def calculate_average(scores):
    return sum(scores) / len(scores)


def get_highest_score(scores):
    return max(scores)


def get_lowest_score(scores):
    return min(scores)


def process_students(student_list):
    print("Students:")
    for name in student_list:
        print(name)
    print(f"Total Students: {len(student_list)}")


def register_students(*students):
    print("Registered Students:")
    for name in students:
        print(name)
    print(f"Total: {len(students)}")
