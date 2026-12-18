class Person:
    def __init__(self, name, address, age):
         self.__name = name
         self.address = address
         self.age = age
         
    @property # Getter
    def name(self):
        return self.__name
    
    @name.setter # Setter
    def name(self, value):
        if value == "":
            raise Exception(
                "Your name can't be empty."
            )
        else:
            self.__name = value
    
    @name.deleter
    def name(self):
        return self.__name
        
    def describe(self):
        return "Person({}, {})".format(self.name, self.age)

    def greet(self):
        print("Greetings from the person " + self.name)

if __name__ == "__main__":
    person1 = Person("Alice", "123 Main St", 30)
    print(person1.describe())
    person1.greet()
    person1.name = "Christine"
    person1.greet()
    try:
        person1.name = ""
    except Exception as e:
        print(f"Error: {e}")

    #del person1.name
    #person1.greet()
