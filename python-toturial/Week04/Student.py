from Person import Person

class Student(Person):
    def __init__(self, name, address, age, student_id):
        super().__init__(name, address, age)
        # Or we can use Person.__init__()
        self.student_id = student_id
        self.courses = []
        
    def enrol_in_course(self, course_code):
        self.courses.append(course_code)
        
    def greet(self):
        print("Greetings from the student " + self.name)
        
    
