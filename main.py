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

    # Normalize if needed (for raw text input)
    student_dict = normalization.normalize_record(student_dict, max_subjects)

    # Now student_dict is ready in memory
    while True:
        print("\nOptions:\n1. Analysis\n2. CRUD Operations\n3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            analysis.analysis_menu(student_dict)
            pass
        elif choice == "2":
            # call CRUD functions here
            storage.crud_menu(student_dict, max_subjects)
        elif choice == "3":
            # Optionally save changes to CSV before exiting
            save_choice = input("Save changes? (y/n): ")
            if save_choice.lower() == "y":
                if io_utils.save_to_csv(student_dict, max_subjects, "modified_file.csv"):
                    print("Sucessfully saved")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
