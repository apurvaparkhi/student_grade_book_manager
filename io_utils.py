import csv 
import normalization
# File reading / writing functions

def text_file_reader(filename):
    """
    Reads the contents of the specified file and returns it as raw lines.
    Returns None if the file is not found.
    """
    with open(filename, 'r', encoding="utf-8") as reader:
        return reader.read()

     
def save_to_csv(stud_dict, max_subjects, save_to_filename):
    """
    Writes student names and marks from a dictionary into a CSV file.

    The CSV will have columns: 'name', 'Marks1', 'Marks2', ..., up to 'Marks{max_subjects}'.
    Student names are stripped of leading/trailing spaces and converted to title case.

    Parameters:
        stud_dict (dict): Dictionary with student names as keys and lists of marks as values.
                          All lists must have length equal to max_subjects.
        max_subjects (int): Number of subjects. Must match the length of each marks list.
        save_to_filename (str): Path or name of the CSV file to write.

    Returns:
        bool: True if CSV was written successfully, False if a PermissionError occurred.
    """
    # save_to_csv() assumes uniform mark lengths. It’s okay after normalization, but add a defensive fallback in case a non-normalized dict is passed.

    marks = [f"Marks{i}" for i in range(1, max_subjects+1)]
    name = ["name"]

    list_of_stud_dict = []

    # Current loop creating list_of_stud_dict can be simplified

    list_of_stud_dict = [
        {"name":stud_name.strip().title(), **{marks[i]:stud_marks[i] if i < len(stud_marks) else 0 for i in range(max_subjects)}} for stud_name, stud_marks in stud_dict.items()
    ]

    fieldnames = name + marks

    try: 
        with open(str(save_to_filename), 'w', newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(list_of_stud_dict)
            return True
    except PermissionError as p:
        print("You don't have the necessary permissions.")
        return False


def load_file(filename):
    '''
    A wrapper that detects the file type and automatically calls the right reader function
    Args: 
    Return: bool : dict or None if error occurs.
    '''
    try:
        if filename.lower().endswith(".txt"):
            text = text_file_reader(filename)
            if text is None:
                return None
            return normalization.text_to_dict(text)
        elif filename.lower().endswith(".csv"):
            stud_dict  = normalization.csv_to_dict(filename)
            if stud_dict is None: 
                return None
            else: 
                return stud_dict
        else:
            print("unsupported file type")
            return None
    except FileNotFoundError:
        print(f"Error: File not found {{filename}}")
        return None          

# Instead of printing errors, functions could optionally return (success, message) tuples for better testing.