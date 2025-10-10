from normalization import normalize_name, validate_marks, handle_missing_grades

# Data model & CRUD helpers
def add_student(student_dict, name, marks, max_subjects):
    '''
    Adds a student record to the student dictionary
    Args:
        student_dict (dict[str, list[float]]): Dictionary with student names as keys 
        and lists of marks as values.
        name str: Name of the student to add.
         marks (list[str] or list[float]): List of marks for the student, can be strings or numbers.
         max_subjects (int): Maximum number of subjects; missing marks are padded with zeros.
    Returns:
        success: bool: True if the student was added, False if the student already exists.
        message: str: Explanation of the operation result.
    '''
    name = normalize_name(name)
    if name in student_dict:
        return False, "Student already exists"
    else: 
        marks = validate_marks(marks)
        marks_final = handle_missing_grades(marks,max_subjects)
        student_dict[name] = marks_final
        return True, "Student added successfully"

def update_student(student_dict, name, new_marks, max_subjects):
    '''
    Update a student record in the student dictionary
    Args:
        student_dict (dict[str, list[float]]): Dictionary with student names as keys 
        and lists of marks as values.
        name str: Name of the student to add.
        new_marks: (list[str]): List of new marks for the student
        max_subjects (int): Maximum number of subjects; missing marks are padded with zeros.
    Returns:
        tuple:
            success: bool: True if the student record was updated, False if the student does not exist.
            message: str: Explanation of the operation result.
    '''
    name = normalize_name(name)
    if name not in student_dict:
        return False, "Student not found"
    else:
        marks = validate_marks(new_marks)
        marks_final = handle_missing_grades(marks, max_subjects)
        student_dict[name] = marks_final
        return True, "Student updated successfully"


def remove_student(student_dict, name):

    """
    Removes a student from student dictionary

    Params: 
        student_dict (dict(str:list[floats])):  Dictionary with student names as keys and lists of marks as values.
        name str: name of student to be removed 
    
    Returns:
        tuple:
            success: bool: True if the student record was removed, False if the student not found.
            message: str: Explanation of the operation result.

    """
    if name not in student_dict:
        return False, "Student not found" 
    else: 
        student_dict.pop(name)
        return True, "Student removed successfully"

def get_student(student_dict, name):
    """
    Retrieves a student record from the student dictionary.

    Args:
    student_dict (dict[str, list[float]]): Dictionary with student names as keys 
        and lists of marks as values.
    name (str): Name of the student to retrieve.

    Returns:
    list[float] or None: The list of marks for the student, or None if the student does not exist.

    """
    student_record = student_dict.get(normalize_name(name))
    if student_record:
        return True, student_record
    else:
        return False, "Student does not exist in the data"
    # return student_dict.get(normalize_name(name)) #returns None if not found

