import normalization
import storage
import io_utils
import analysis


def main():
    filename = input("Enter filename to load: ")

    # Load file (txt or csv) and get dictionary
    student_dict = io_utils.load_file(filename)
    if student_dict is None:
        print("Error: Could not load file. Exiting program.")
        return
    
    # max_subjects 
    max_subjects = normalization.compute_max_subjects(student_dict)

    # Now student_dict is ready in memory
    while True:
        print("\nOptions:\n1. Analysis\n2. CRUD Operations\n3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            analysis.analysis_menu(student_dict)
            pass
        elif choice == "2":
            # call CRUD functions here
            crud_menu(student_dict, max_subjects)
        elif choice == "3":
            # Optionally save changes to CSV before exiting
            save_choice = input("Save changes? (y/n): ")
            if save_choice.lower() == "y":
                if io_utils.save_to_csv(student_dict, max_subjects, "modified_file.csv"):
                    print("Sucessfully saved")
            break
        else:
            print("Invalid choice. Try again.")


def crud_menu(student_dict, max_subjects):
    while True:
        print("\nOptions:")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Remove Student")
        print("4. Get Student")
        print("5. Back to Main Menu")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            name = input("Enter name: ")
            marks = [m.strip() for m in input("Enter marks (comma separated): ").split(",")]
            success, message = storage.add_student(student_dict, name, marks, max_subjects)
            print(message)

        elif choice == "2":
            name = input("Enter name to update: ")
            marks = [m.strip() for m in input("Enter new marks (comma separated): ").split(",")]
            success, message = storage.update_student(student_dict, name, marks, max_subjects)
            print(message)

        elif choice == "3":
            name = input("Enter name to remove: ")
            success, message = storage.remove_student(student_dict, name)
            print(message)

        elif choice == "4":
            name = input("Enter name: ")
            marks = storage.get_student(student_dict, name)
            if marks is not None:
                print(f"Marks of {name}: {marks}")
            else:
                print(f"No record found for {name}.")

        elif choice == "5":
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
