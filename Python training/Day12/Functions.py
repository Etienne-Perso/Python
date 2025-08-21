#Functions in python
"""
A function is s set of statements upon calling performs certain task.
Avoid
    code duplication
    memory issue
    code maintenance

Types of functions
built in:
        print(), id(), type(), eval(), int(), etc

User Defined Functions:
        programmers develop functions explicitly according to business requirements

Syntax of User Defined Functions
def function_name(inputs or parameters):
        statement1
        statement2
        statement3
        etc...
        return result

Inputs or parameters and return are optional

Parameters --> inputs to the function -->formal arguments.
Arguments --> actual values passed to input during function call

C,C++,Java --> we call functions as methods ---> returns only one value
Python ---> we call them functions --> any number of values

"""

# print("Hello dev Jonny")
# print("Hello dev Jonny")
# print("Hello dev Jonny")
# print("Hello dev Jonny")
# print("Hello dev Jonny")

#Function declaration
# def simple_function():
#     """this a simple function to print multiple lines in one shot"""
#     print("Hello dev Jonny")
#     print("Hello dev Jonny")
#     print("Hello dev Jonny")
#     print("Hello dev Jonny")
#     print("Hello dev Jonny")
#
# #Function calling or invocation
# simple_function()
# simple_function()

# def simple_function(name):
#     print(f"Hello dev {name}")
#
# simple_function("Jonny") #Hello dev Jonny
# simple_function("Betty") #Hello dev Betty
# simple_function("Kate") #Hello dev Kate

#No argument no return value
# def func():
#     print("hello")

# func() #hello
# x=func() # I can store this function in a variable because it has no return value
# print(func()) #None because the function returns nothing (None in python)

#With argument no return value
# def func(name):
#     print(f"Hello dev {name}")
#
# func("Jonny") #Hello dev Jonny
# print(func("Jonny")) #None

#With argument with return value
# def func(name):
#     return f"Hello {name}"
#
# func("Jonny")  #when I run this, nothing is displayed in the console
# x=func("Jonny") #because the function is returning a value. This value I can store it in a variable
# print(x) #Hello Jonny

#No argument with return value
# def func():
#     return f"Hello Jonny", "
#
# func() #when I run this, nothing is displayed in the console
# x=func() #because the function is returning a value. This value I can store it in a variable
# print(x)#Hello Jonny


def func():
    return f"Hello Jonny", "Hello Betty", "Hello John"

x=func()
print(x) #('Hello Jonny', 'Hello Betty', 'Hello John') it returns multiple values





