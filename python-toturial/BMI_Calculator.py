# Program for calculating BMI (Body Mass Index)
height = float(input("Enter your height in metres: "))
weight = float(input("Enter your weight in KG: "))

# BMI = weight (kg) / (height (m))^2
# Use ** for expenentiation
BMI_result = weight / height ** 2
print(f"Your BMI is {BMI_result:.2f}")
