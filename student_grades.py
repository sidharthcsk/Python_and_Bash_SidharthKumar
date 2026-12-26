"""Add, update, and display student grades."""


def main() -> None:
    grades: dict[str, int] = {}

    while True:
        print("\nStudent Grades Menu")
        print("1. Add a new student")
        print("2. Update an existing student's grade")
        print("3. Print all student grades")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            name = input("Enter student name: ").strip()
            if not name:
                print("Student name cannot be empty.")
                continue
            if name in grades:
                print(f"{name} already exists. Use option 2 to update the grade.")
                continue
            try:
                grade = int(input("Enter grade: "))
                grades[name] = grade
                print(f"{name} added with grade {grade}.")
            except ValueError:
                print("Invalid grade. Please enter a whole number.")

        elif choice == "2":
            name = input("Enter student name to update: ").strip()
            if name not in grades:
                print(f"{name} does not exist.")
                continue
            try:
                grade = int(input("Enter the new grade: "))
                grades[name] = grade
                print(f"{name}'s grade updated to {grade}.")
            except ValueError:
                print("Invalid grade. Please enter a whole number.")

        elif choice == "3":
            print("\nAll Student Grades")
            if not grades:
                print("No student grades available.")
            else:
                for name, grade in grades.items():
                    print(f"{name}: {grade}")

        elif choice == "4":
            print("Exiting Student Grades.")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
