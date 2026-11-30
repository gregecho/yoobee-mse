def score_grade_converter(score):
    if score >= 90:
        return "A"
    elif 80 <= score <= 89:
        return "B"
    elif 70 <= score <= 79:
            return "C"
    elif 60 <= score <= 69:
            return "D"
    else:
        return "F"
    
def grade_classifier():
    # For a list of integers (e.g., user enters: 10 20 30)
    scores = [int(x) for x in input("Enter scores separated by spaces: ").split()]
    for score in scores:
        grade = score_grade_converter(score)
        print(f"Your score is {score} and grade is {grade}")

grade_classifier()