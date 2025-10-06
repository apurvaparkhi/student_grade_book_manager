from normalization import normalize_name, validate_marks, handle_missing_grades
# Data model & CRUD helpers
def add_student(student_dict, name, marks, max_subjects):
    name = normalize_name(name)
    if name in student_dict:
        return False 
    else: 
        marks = validate_marks(marks)
        marks_final = handle_missing_grades(marks,max_subjects)
        student_dict[name] = tuple(marks_final)
        return True 

def update_student(student_dict, name, new_marks, max_subjects):
    name = normalize_name(name)
    if name not in student_dict:
        return False
    else:
        marks = validate_marks(new_marks)
        marks_final = handle_missing_grades(marks, max_subjects)
        student_dict[name] = tuple(marks_final)
        return True


def remove_student(student_dict, name):
    if name not in student_dict:
        return False 
    else: 
        student_dict.pop(name)
        return True

def get_student(student_dict, name):
    return student_dict.get(normalize_name(name)) #returns None if not found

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
            marks = [float(m.strip()) for m in input("Enter marks (comma separated): ").split(",")]
            success = add_student(student_dict, name, marks, max_subjects)
            print("Student added." if success else "Student already exists.")

        elif choice == "2":
            name = input("Enter name to update: ")
            marks = [float(m.strip()) for m in input("Enter new marks (comma separated): ").split(",")]
            success = update_student(student_dict, name, marks, max_subjects)
            print("Student updated." if success else "Student not found.")

        elif choice == "3":
            name = input("Enter name to remove: ")
            success = remove_student(student_dict, name)
            print("Student removed." if success else "Student not found.")

        elif choice == "4":
            name = input("Enter name: ")
            marks = get_student(student_dict, name)
            if marks is not None:
                print(f"Marks of {name}: {marks}")
            else:
                print(f"No record found for {name}.")

        elif choice == "5":
            break

        else:
            print("Invalid choice. Try again.")
