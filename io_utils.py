import csv 
import normalization
# File reading / writing functions

def text_file_reader(filename):
    """
    Reads the contents of the specified file and returns it as raw lines.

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
        bool : True if saved to csv, false if not saved
        str : message corresponding to success of operation



    """

    marks = [f"Marks{i}" for i in range(1, max_subjects+1)]
    name = ["name"]
    list_of_stud_dict = [
        {"name":stud_name.strip().title(), **{marks[i]:stud_marks[i] if i < len(stud_marks) else 0 for i in range(max_subjects)}} for stud_name, stud_marks in stud_dict.items()
    ]

    fieldnames = name + marks

    try: 
        with open(str(save_to_filename), 'w', newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(list_of_stud_dict)
            return True, "Successfully saved data to the csv file"
    except PermissionError:
        return False, "You don't have the necessary permissions."


def load_file(filename):
    """
    Detects file type, reads it, and returns a normalized student dictionary.
    """
    try:
        # Read raw data
        if filename.lower().endswith(".txt"):
            text = text_file_reader(filename)
            if text is None:
                return None, "File is empty or unreadable."
            stud_dict = normalization.text_to_dict(text)
        elif filename.lower().endswith(".csv"):
            stud_dict = normalization.csv_to_dict(filename)
            if not stud_dict:
                return None, "File is empty or invalid."
        else:
            return None, "Unsupported file type. Only .txt and .csv are allowed."

        # Normalization
        max_subjects = normalization.compute_max_subjects(stud_dict)
        stud_dict = normalization.normalize_record(stud_dict, max_subjects)
        return stud_dict, "Successfully loaded and normalized file."

    except FileNotFoundError:
        return None, f"Error: File '{filename}' not found"
    except Exception as e:
        return None, f"Unexpected error while loading"
    
     

# Instead of printing errors, functions could optionally return (success, message) tuples for better testing.