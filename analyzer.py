def file_reader(filename):
    """
    Reads the contents of the specified file and returns it as a dictionary.
    Returns None if the file is not found.
    """
    try:
        with open(filename, 'r') as reader:
            text = reader.read()
            text = text.splitlines()
            student_marks = {}
            for i in text:
                field = i.split(sep = ",")
                student_marks[field[0]] = field[1:]
            return student_marks
    except FileNotFoundError as fnf:
        print(f"file not found: {filename}")
        return None

# result = file_reader('students.txt')
# print("DEBUG:", result, type(result))

def avg_calculator(student_marks):

    for names, marks in student_marks.items():
        marks_sum = 0
        for i in marks:
            marks_sum += int(i)
        student_marks[names] = marks_sum/len(marks)  
    return student_marks

def top_student(avg_student_marks):
    sorted_student_marks = sorted(avg_student_marks.items(),key=lambda item:(-item[1]))
    return sorted_student_marks[0][0]

def lowest_student(avg_student_marks):
    sorted_student_marks = sorted(avg_student_marks.items(),key=lambda item:(item[1]))
    return sorted_student_marks[0][0]

def class_summary(avg_student_marks):
    sum_of_avg = 0
    for avg in avg_student_marks.values():
        sum_of_avg += avg
    class_avg = sum_of_avg/len(avg_student_marks)
    no_of_students = len(avg_student_marks)
    print(f"Number of students in class: {no_of_students}")
    print(f"Overall average score: {class_avg}")
    return None


result = file_reader('students.txt')
average = avg_calculator(result)
print(average)
print(top_student(average))
print(lowest_student(average))


    


    
