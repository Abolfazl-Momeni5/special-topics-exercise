from students import add_student
from grades import add_grade, calculate_average
from reports import get_passed_students


def main():
    students = {
        "101": {"name": "سارا", "scores": [18, 16]},
        "102": {"name": "علی", "scores": [8, 10]},
        "103": {"name": "مینا", "scores": []}
    }

    while True:
        print("\n--- Grade Manager ---")
        print("1. ثبت دانشجو")
        print("2. ثبت نمره")
        print("3. نمایش میانگین دانشجو")
        print("4. نمایش دانشجویان قبول‌شده")
        print("5. خروج")

        choice = input("انتخاب شما: ").strip()

        try:
            if choice == "1":
                student_id = input("شناسه دانشجو: ").strip()
                name = input("نام دانشجو: ").strip()

                add_student(students, student_id, name)
                print("دانشجو با موفقیت ثبت شد")

            elif choice == "2":
                student_id = input("شناسه دانشجو: ").strip()
                score = float(input("نمره: "))

                add_grade(students, student_id, score)
                print("نمره با موفقیت ثبت شد")

            elif choice == "3":
                student_id = input("شناسه دانشجو: ").strip()

                if student_id not in students:
                    raise ValueError("دانشجو پیدا نشد")

                scores = students[student_id]["scores"]
                average = calculate_average(scores)

                if average is None:
                    print("هنوز نمره‌ای ثبت نشده است")
                else:
                    print(f"میانگین دانشجو: {average:.2f}")

            elif choice == "4":
                passed = get_passed_students(students)

                if passed:
                    print("دانشجویان قبول‌شده:")

                    for name in passed:
                        print(name)
                else:
                    print("دانشجوی قبول‌شده‌ای وجود ندارد")

            elif choice == "5":
                print("خروج از برنامه")
                break

            else:
                print("گزینه نامعتبر است")

        except ValueError as error:
            print(f"خطا: {error}")


if __name__ == "__main__":
    main()