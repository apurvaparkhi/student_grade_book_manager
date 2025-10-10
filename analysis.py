def avg_calculator(student_marks):
    """
    Calculate average marks for each student

    Args:
        student_marks (dict[str, list[int]]): Mapping of student names to their marks 
    
    Returns:
        dict[str, float]: Mapping of student names to their average marks
    
    """
    return{name: sum(marks)/len(marks) if marks else 0
           for name, marks in student_marks.items()
             }
    # avg_dict = {}
    # for names,marks in student_marks.items():
    #     if len(marks) == 0:
    #         avg_dict[names] = 0
    #     else:
    #         marks_sum = sum(marks)
    #         avg_dict[names] = marks_sum/len(marks)
    # return avg_dict 


def top_students(avg_dict):
    """
    Find the students with highest average score

    Args: 
        avg_dict(dict[str, float]): Mapping of student names to their average marks 
    
    Returns: 

        dict: A dictionary with:
        "students":list[str]: Names of the students with the highest score.
        "highest_score":float: The highest average score.
    """
    # sorted_avg = sorted(avg_dict.items(), key=lambda item:-item[1])

    # highest_score = sorted_avg[0][1]
    # top_names = [sorted_avg[0][0]]

    # for i in range(1,len(sorted_avg)):
    #     if sorted_avg[i][1] == highest_score:
    #         top_names.append(sorted_avg[i][0])
    #     else:
    #         break
    

    highest_score = max(avg_dict.values())
    top_names = [name for name, avg in avg_dict.items() if avg == highest_score ]
    top_dict = {"students": top_names, "highest_score": highest_score}

    return top_dict

def lowest_students(avg_dict):
    """
    Find the students with lowest average score.

    Args:
        avg_dict (dict[str,float]): Mapping of student names to their average marks 
    
    Returns: 
        dict: A dictionary with:
        "students":list[str]: Names of the students with
        lowest score
        "lowest_score":float: The lowsest average score.

    """
    if not avg_dict:
        return {"students": [], "lowest_score": None}

    lowest_score = min(avg_dict.values())
    low_names = [name for name, avg in avg_dict.items() if avg == lowest_score]

    return {"students": low_names, "lowest_score": lowest_score}



def class_summary(avg_dict):
    """
    Returns a summary of class performance statistics.

    Args:
        avg_dict (dict[str, float]): Mapping of student names to their average marks

    Returns:
        dict: A dictionary with:
            "class_average" (float): The average score of the class.
            "highest_score" (float): The highest average score.
            "lowest_score" (float): The lowest average score.
            "student_count" (int): The number of students.
            "score_range" (float): The difference between highest and lowest scores.
            "pass_percent" (float): Percentage of students with average marks > 40.

    """
    if not avg_dict:
        return {
        "class_average": 0,
        "highest_score": 0,
        "lowest_score": 0,
        "student_count": 0,
        "score_range": 0,
        "pass_percent": 0
    }

    class_avg = sum(avg_dict.values())/len(avg_dict.values())
    highest_score = max(avg_dict.values())
    lowest_score = min(avg_dict.values())
    student_count = len(avg_dict)
    score_range = highest_score - lowest_score
    pass_percent = (len([avg_marks for avg_marks in avg_dict.values() if avg_marks>40])/len(avg_dict))*100

    summary_dict = {"class_average": class_avg, "highest_score": highest_score, "lowest_score": lowest_score, "student_count": student_count, "score_range":score_range, "pass_percent":pass_percent}

    return summary_dict

def grade_distribution(avg_dict):
    """
     Returns histogram or category counts

    """
    histogram = {"A": 0, "B": 0, "C": 0, "D":0, "F":0}
    avg_marks = avg_dict.values()
    for m in avg_marks:
        if 90 <= m <= 100:
            histogram["A"] = histogram.get("A",0)+1
        elif 80 <= m < 90:
            histogram["B"] = histogram.get("B",0)+1
        elif 70 <= m < 80:
            histogram["C"] = histogram.get("C",0)+1
        elif 60 <= m < 70:
            histogram["D"] = histogram.get("D",0)+1
        else:
            histogram["F"] = histogram.get("F",0)+1
    return histogram


def analysis_pdf(avg_dict, filename):
    pass


    
