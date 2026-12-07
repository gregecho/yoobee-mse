from typing import Optional


class Student:
    def __init__(self, name: str, address: str, age: int, id: Optional[int] = None):
        self.id = id
        self.name = name
        self.address = address
        self.age = age
            
    def display(self):
        return f"""Student info: 
                ID:{self.id}, Name: {self.name},
                Age: {self.age}, Address: {self.address}"""
            