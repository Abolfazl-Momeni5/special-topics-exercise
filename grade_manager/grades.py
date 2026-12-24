def add_grade(students, student_id, score):
    if student_id not in students:
        raise ValueError("دانشجو پیدا نشد")

    if not 0 <= score <= 20:
        raise ValueError("نمره باید بین 0 تا 20 باشد")

    students[student_id]["scores"].append(score)


def calculate_average(scores):
    if len(scores) == 0:
        return None

    return sum(scores) / len(scores)