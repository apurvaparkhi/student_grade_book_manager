# main.py
from analyzer import file_reader, avg_calculator, top_student, lowest_student, class_summary

def run_gradebook():
    print("=== Student Gradebook Analyzer ===")
    filename = input("Enter the filename (e.g., students.txt): ")

    # Step 1: Read file
    student_data = file_reader(filename)
    if not student_data:
        return  # stop if file not found

    # Step 2: Calculate averages
    avg_marks = avg_calculator(student_data)

    # Step 3: Print individual averages
    print("\n--- Student Averages ---")
    for student, avg in avg_marks.items():
        print(f"{student}: {avg:.2f}")

    # Step 4: Top and lowest students
    top = top_student(avg_marks)
    low = lowest_student(avg_marks)
    print(f"\nTop student: {top}")
    print(f"Lowest student: {low}")

    # Step 5: Class summary
    print("\n--- Class Summary ---")
    class_summary(avg_marks)


if __name__ == "__main__":
    run_gradebook()
