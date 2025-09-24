from studentReport.grade_manager import GradeManager

def get_subject_scores():
    subjects = {}
    while True:
        subject = input("Enter subject name (or press enter to finish): ").strip()
        if subject == "":
            break
        try:
            score = float(input(f"Enter score for {subject}: "))
            if 0 <= score <= 100:
                subjects[subject] = score
            else:
                print("Score must be between 0 and 100.")
        except ValueError:
            print("Invalid score. Enter a number.")
    return subjects

def menu():
    manager = GradeManager()
    manager.load_from_file()

    while True:
        print("\n\u2605 Student Report Card Manager")
        print("1. Add Student")
        print("2. Update Scores")
        print("3. View Report")
        print("4. Delete Student")
        print("5. Save Data")
        print("6. Exit")

        choice = input("Select an option (1–6): ").strip()

        if choice == "1":
            name = input("Enter student name: ").strip()
            subjects = get_subject_scores()
            manager.add_student(name, subjects)
            print("✅ Student added successfully.")

        elif choice == "2":
            sid = input("Enter student ID: ").strip()
            subject = input("Enter subject to update/add: ").strip()
            try:
                score = float(input("Enter score: "))
                if 0 <= score <= 100:
                    manager.update_scores(sid, subject, score)
                    print("✅ Score updated.")
                else:
                    print("Score must be between 0 and 100.")
            except ValueError:
                print("Invalid score. Enter a number.")

        elif choice == "3":
            sid = input("Enter student ID: ").strip()
            manager.view_report(sid)

        elif choice == "4":
            sid = input("Enter student ID to delete: ").strip()
            manager.delete_student(sid)
            print("🗑️ Student deleted.")

        elif choice == "5":
            manager.save_to_file()
            print("💾 Data saved to grades.json.")

        elif choice == "6":
            manager.save_to_file()
            print("👋 Goodbye!")
            break

        else:
            print("⚠️ Invalid option. Please try again.")

if __name__ == "__main__":
    menu()