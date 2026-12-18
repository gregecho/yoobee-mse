def practice_001():
    def calculate_area(length, width, height):
        return length * width * height

    def calculate_perimeter(length, width, height):
        return 4 * (length * width * height)

    def print_dimensions(length, width, height):
        print(f"Length: {length}, Width: {width}, Height: {height}")

    # Using the functions
    length = 5
    width = 3
    height = 2

    print(calculate_area(length, width, height))
    print(calculate_perimeter(length, width, height))
    print_dimensions(length, width, height)

#practice_001()

class Box:
    def __init__(self, length, width, height):
         self.length = length
         self.width = width
         self.height = height
         
    def calculate_area(self):
            return self.length * self.width * self.height
    
    def calculate_perimeter(self):
        return 4 * (self.length * self.width * self.height)

    def print_dimensions(self):
        print(f"Length: {self.length}, Width: {self.width}, Height: {self.height}")
        
# Using the class
box = Box(5,3,2)
print(box.calculate_area())
print(box.calculate_perimeter())
box.print_dimensions()

class Person:
    def __init__(self, name, address, age):
         self.name = name
         self.address = address
         self.age = age
        
    def describe(self):
        return "Person({}, {})".format(self.name, self.age)

    def greet(self):
        print("Greetings from the person " + self.name)
        
print("--------------------------------------")

person1 = Person("Alice", "123 Main St", 30)
print(person1.describe())
person1.greet()
person1.name = "Christine"
person1.greet()
#del person1.name
person1.greet()


from Student import Student

student = Student("Alice", "123 Main St", 30, "270991732")
student.greet()

# Encapsulation
print("--------------------------------------")
student1 = Student("Greg Li", "China", 18, 57)
student1.greet()
student1.name="Isabel"
student1.greet()

    