"""
In Python, any variable assigned inside a function or method 
is treated as a local variable by default.
This is an intentional design choice in Python to protect your code 
from accidental side effects. If functions automatically modified 
global variables whenever you used the = operator, 
you could easily overwrite important data elsewhere in your program 
just by reusing a common variable name
"""
x = 10
def blah():
    print(x)
    #x = 20 
    # # Cannot reassign the global within method. 
    #UnboundLocalError: local variable 'x' referenced before assignment
blah()

x = 10
def blah():
    global x # But can assign to a global variable using a global statement:
    print("In blah, x = ", x)
    x = 20
    
print("Initially, x = ", x)
blah()
print("Post-blah, x = ", x)


def our_max(first, *rest):
    biggest = first
    for value in rest:
        if value > biggest:
            biggest = value
    return biggest

print(our_max(5,4,3,2,43,2))
print(max(5,4,3,2,43,2))

def foo(x=42):
    print(x)

def foo2(x, y=10, *z):
    print(x,y,z)

foo(15) #15
#foo(15,30) # Error
foo() #42
#foo(y=50) # Error
foo2(10,20,30,40,50)

"""**kwargs to capture all remaining keyworkd arguments in to a dictionary"""
def kwarg_demo(**kwargs):
    print(kwargs)

kwarg_demo(name="Fred", age=20) # {'name': 'Fred', 'age': 20}