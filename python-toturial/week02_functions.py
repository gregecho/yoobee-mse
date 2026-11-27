print(int(123.12))

def square(number): # number is a parameter
    return number * number
print(square(5)) # The aregument is a literal value
print(square(2 + 3 * 5)) # The argument is an expression


def fahrenheit(degrees_c):
    return degrees_c * 9 / 5 + 32

print(fahrenheit(0))
print(fahrenheit(25))


## Exercise with return value and void
def print_highest_mark(marks):
    print(max(marks))
    
def highest_mark(marks):
    return max(marks)

marks = [78, 92, 85]
print_highest_mark(marks)
top = highest_mark(marks)
print(top + 5)

print('------------------------')

s = "hello world"
print(s.capitalize())
print(s.find("world", 0,5)) # -1 not found
print(s.lower())
print(s.upper())
print(s.startswith("world", 6)) # True
print(s.split(' '))
s = "Hello {name}, you are {age} years old"
print(s.format(name="Alice", age=30))
