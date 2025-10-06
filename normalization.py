# Data cleaning & validation
import csv

def text_to_dict(text):
    """
    Converts raw text containing student marks to dictionary 
    """
    records_dict = {}
    records = text.splitlines()
    for s in records: 
        split_records = s.split(sep = ",")
        name = split_records[0]
        marks = split_records[1:]
        records_dict[name] = marks 

    return records_dict


def normalize_name(name):
    '''
    Strips white spaces from the names of students and corrects case of letters
    '''
    return name.strip().title()

def handle_missing_grades(marks, max_subjects):
    '''
    Pads with zeros 
    '''
    while len(marks)<max_subjects:
        marks.append(0)
    
    return marks 

def validate_marks(marks):
    '''
      convert to int or replace invalid entries with 0
    '''
    validated = []
    for m in marks:
        try: 
            validated.append(float(m))
        except ValueError:
            validated.append(0)
    return validated


def normalize_record(record, max_subjects):
    """
    Normalizes a student's record by standardizing subject names, validating marks, and handling missing grades.
    Args:
        record (dict): A dictionary where keys are raw subject names and values are marks (could be lists or other formats).
        max_subjects (int): The maximum number of subjects expected for normalization.
    Returns:
        dict: A dictionary with normalized subject names as keys and tuples of processed marks as values.
    Note:
        This function relies on the helper functions `normalize_name`, `validate_marks`, and `handle_missing_grades` to process each entry.
    """

    normalized = {}

    for raw_name,marks in record.items():
        name = normalize_name(raw_name)
        marks = validate_marks(marks)
        marks = handle_missing_grades(marks, max_subjects)
        normalized[name] = tuple(marks)

    return normalized

def compute_max_subjects(records):
    """
    Returns maximum number of subjects of all students
    """
    return max(len(marks) for marks in records.values()) 

def csv_to_dict(filename):
        """
        Reads a CSV file and converts its contents into a dictionary.
        Each row in the CSV file should contain a student's name followed by their marks.
        The student's name is used as the key (with leading/trailing whitespace removed and title-cased),
        and the marks are stored as a list of floats. If a mark cannot be converted to a float,
        it is replaced with 0.
        Args:
            filename (str): The path to the CSV file to read.
        Returns:
            dict or None: A dictionary mapping student names to lists of marks,
            or None if the file is not found.
        Raises:
            None: Any FileNotFoundError is handled internally and a message is printed.
        """
    
        try:
            with open(filename, mode='r') as csv_file:
                csv_reader = csv.reader(csv_file)
                row_dict = {}
                for row in csv_reader:
                    if not row:
                        continue
                    name = row[0].strip().title()
                    marks = []
                    for m in row[1:]:
                        try:
                            marks.append(float(m))
                        except ValueError:
                            marks.append(0)
                    row_dict[name] = marks
            return row_dict
        except FileNotFoundError:
            print(f"file not found: {filename}")
        return None







