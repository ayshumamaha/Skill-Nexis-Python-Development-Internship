def calculate_average(marks):
    return sum(marks) / len(marks)


def assign_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def main():
    print("===== STUDENT GRADE CALCULATOR =====")

    try:
        number_of_subjects = int(input("Enter number of subjects: "))
        if number_of_subjects <= 0:
            print("Number of subjects must be greater than zero.")
            return

        marks = []

        for i in range(number_of_subjects):
            while True:
                try:
                    mark = float(input(f"Enter marks for Subject {i + 1} (0-100): "))
                    if 0 <= mark <= 100:
                        marks.append(mark)
                        break
                    print("Marks must be between 0 and 100.")
                except ValueError:
                    print("Invalid input. Please enter a number.")

        total = sum(marks)
        average = calculate_average(marks)
        grade = assign_grade(average)

        print("\n===== STUDENT RESULT =====")
        print(f"Total Marks: {total:.2f} / {number_of_subjects * 100}")
        print(f"Average: {average:.2f}%")
        print(f"Grade: {grade}")

    except ValueError:
        print("Invalid input. Please enter a valid whole number of subjects.")


if __name__ == "__main__":
    main()
