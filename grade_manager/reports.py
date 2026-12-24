from grades import calculate_average


def get_passed_students(students):
    passed_students = []

    for student in students.values():
        average = calculate_average(student["scores"])

        if average is not None and average >= 10:
            passed_students.append(student["name"])

    return passed_students