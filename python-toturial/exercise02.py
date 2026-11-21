
# This program will ask the user to input two numbers 
# and then calculate the sum and product of those numbers.
number1 = float(input("Please enter number1: "))
number2 = float(input("Please enter number2: "))

# Do sum calculations
sum_result = number1 + number2
# Do product calculations
product_result = number1 * number2
# Print the results
print(f"Sum result is: {sum_result:.2f}, Product result is: {product_result:.2f}")

# product_result = 1
# sum_result = 0
# # Use for loop to reduce the duplication code
# for index in range(1,3):
#     number = float(input(f"Please enter number{index}: "))
#     # Sum inputs
#     sum_result += number
#     # Product inputs
#     product_result *= number

# print(f"Sum result is: {sum_result:.2f}, Product result is: {product_result:.2f}")