import normalization
import storage
import io_utils
import analysis
import os

def main():


    while True:
        filename = input("Enter filename to load (or 'q' to quit): ")
        if filename.lower() =='q':
            print('Exiting program')
            return 

        # Load file (txt or csv) and get dictionary
        student_dict, message = io_utils.load_file(filename)
        print(message)
        if student_dict:
            break
            
    
    
    # max_subjects 
    max_subjects = normalization.compute_max_subjects(student_dict)

    # Now student_dict is ready in memory
    while True:
        print("\nOptions:\n1. Analysis\n2. CRUD Operations\n3. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            analysis_menu(student_dict)
        elif choice == "2":
            crud_menu(student_dict, max_subjects)
        elif choice == "3":
            while True:
                save_filename = input("Enter filename (with .csv) or 'q' to cancel: ").strip()
                if save_filename.lower() == 'q':
                    print("Save cancelled.")
                    break
                filename, message = validating_save_filename(save_filename)
                if filename:
                    saved, message = io_utils.save_to_csv(student_dict, max_subjects, filename)
                    print(message)
                    break
            break

        else:
            print("Invalid choice. Try again.")

def validating_save_filename(filename):
    """
    Validates a filename for saving a CSV file.

    Args:
        filename (str): Filename input by the user.

    Returns:
        tuple:
            valid_filename (str or None): Returns the valid filename, or None if invalid/cancelled.
            message (str): Explanation for failure or confirmation.
    """
    if not filename:
        return None, "No filename provided."
    elif not filename.lower().endswith(".csv"):
        return None, "Filename must end with .csv."
    elif os.path.exists(filename):
        overwrite = input(f"{filename} already exists. Overwrite? (y/n): ").strip().lower()
        if overwrite != "y":
            return None, "Save cancelled by user."
        else:
            return filename, "File will be overwritten."
    else:
        return filename, "Filename is valid."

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
            found, result = storage.get_student(student_dict, name)
            if found:
                print(f"Marks of {name}: {result}")
            else:
                print(result)
                

        elif choice == "5":
            break

        else:
            print("Invalid choice. Try again.")


def analysis_menu(student_dict):
    while True:
        # Compute averages once per loop
        avg_dict = analysis.avg_calculator(student_dict)

        print("\nAnalysis Menu:")
        print("1. Average marks of every student")
        print("2. Top students")
        print("3. Lowest students")
        print("4. Class summary")
        print("5. Grade distribution")
        print("6. Back to main menu")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            (print(analysis.avg_calculator(student_dict)))

        elif choice == "2":
            top = analysis.top_students(avg_dict)
            print("\nTop Student(s):")
            print(top["students"], top["highest_score"])

        elif choice == "3":
            low = analysis.lowest_students(avg_dict)
            print("\nLowest Student(s):")
            print(f"{low['students']}: {low['lowest_score']}")

        elif choice == "4":
            summary = analysis.class_summary(avg_dict)
            print("\nClass Summary:")
            for k, v in summary.items():
                print(f"{k}: {v}")

        elif choice == "5":
            dist = analysis.grade_distribution(avg_dict)
            print("\nGrade Distribution:")
            for grade, count in dist.items():
                print(f"{grade}: {count}")

        elif choice == "6":
            break

        else:
            print("Invalid choice. Try again.")



if __name__ == "__main__":
    main()
