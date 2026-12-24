def add_student(students, student_id, name):
    if student_id in students:
        raise ValueError("شناسه دانشجو تکراری است")

    students[student_id] = {
        "name": name,
        "scores": []
    }