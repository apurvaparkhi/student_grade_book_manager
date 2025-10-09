# Data cleaning & validation
import csv
import logging

logging.basicConfig(
    filename = 'data_cleaning.log',
    level=logging.INFO,
    format="%(asctime)s -%(levelname)s: %(message)s"
)

def text_to_dict(text):
    """
    Converts raw text containing student marks to dictionary 
    """
    records_dict = {}
    # ensure that blank lines are not included into records list
    records = [line for line in text.splitlines() if line.strip() ] # skip empty lines 
    # records = text.splitlines()
    for s in records: 
        split_records = [item for item in s.split(",")] 
        name = split_records[0]
        if not name:
            continue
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
    new_marks = marks.copy() 
    while len(new_marks)<max_subjects:
        new_marks.append(0)
    return new_marks 

def validate_marks(marks):
    '''
      convert to int or replace invalid entries with 0
    '''
    invalid_count = 0 

    validated = []
    for m in marks:
        try: 
            validated.append(float(m))
        except ValueError:
            validated.append(0)
            invalid_count +=1
    if invalid_count >0:
        logging.warning(f"{invalid_count} invalid mark(s) replaced with 0.")
            
    return validated


def normalize_record(record, max_subjects):
    """
    Normalizes a student's record by standardizing subject names, validating marks, and handling missing grades.
    Args:
        record (dict): A dictionary where keys are raw subject names and values are marks (could be lists or other formats).
        max_subjects (int): The maximum number of subjects expected for normalization.
    Returns:
        dict: A dictionary with normalized subject names as keys and lists of processed marks as values.
    Note:
        This function relies on the helper functions `normalize_name`, `validate_marks`, and `handle_missing_grades` to process each entry.
    """

    normalized = {}

    for raw_name,marks in record.items():
        name = normalize_name(raw_name)
        marks = validate_marks(marks)
        marks = handle_missing_grades(marks, max_subjects)
        normalized[name] = marks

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
        Args:
            filename (str): The path to the CSV file to read.
        Returns:
            dict or None: A dictionary mapping student names to lists of marks,
            or None if the file is not found.
        """
        with open(filename, mode='r') as csv_file:
            csv_reader = csv.reader(csv_file)
            row_dict = {}
            for row in csv_reader:
                if not row:
                    continue
                name = row[0]
                marks = row[1:]
                row_dict[name] = marks
            return row_dict








