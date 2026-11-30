def get_bmi_category(bmi_score):
    """Determine BMI category based on the BMI score.

    Args:
        bmi_score: The calculated BMI value

    Returns:
        str: The BMI category (Underweight, Normal weight, Overweight, or Obese)
    """
    if bmi_score < 18.5:
        return "Underweight"
    elif bmi_score < 25:
        return "Normal weight"
    elif bmi_score < 30:
        return "Overweight"
    else:
        return "Obese"


def bmi_calculator():
    # Program for calculating BMI (Body Mass Index)
    height = float(input("Enter your height in metres: "))
    weight = float(input("Enter your weight in KG: "))

    # BMI = weight (kg) / (height (m))^2
    # Use ** for expenentiation
    bmi_score = weight / height ** 2

    # Interpret the BMI score to categories
    category = get_bmi_category(bmi_score)

    print(f"Your BMI is {bmi_score:.2f} and you are {category}")

bmi_calculator()