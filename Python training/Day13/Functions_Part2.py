# Functions in python
"""
def func(inputs or parameters):
    ------
    ------
    ------
    return result
func(actual arguments)
inputs or parameters --> formal arguments

Types of arguments:
-------------------
1)Positional arguments: arguments passed to a function in correct positional order.
                      Changing order will change the result or throw an error.
                      The number of argument is important, count matters

2)Keyword arguments: arguments with parameter names. order does not matter but count matters
                     We can use both positional and keyword arguments simultaneously but first positional then keyword
3)Default arguments:Assign default values to parameters
                    if not provided during function call default values are considered

4)Variable length arguments: Length of parameters is not fixed. we can pass any number
                             of arguments(even zero) using *.
                             values are stored as a tuple.

5)Keyword variable length arguments: Use **kwargs for keyword variable-length arguments.
                                     It stores arguments as a dictionary with keys and values.

Types of Functions: A function can take another function as an argument
                    return another function as a result

1)First-order Functions: Do not take functions as arguments.
                         Do not returns a function as its results.
                         Only operate on basic data types.

2)High-Order Functions: map(), filter(), reduce()...
                        Takes one or more functions as arguments.
                        Returns a function as its result.

3)First-Class Functions: Assigned to variables (i.e, treated as a value).
                         Passed as arguments to other functions.
                         Returned from other functions.

Function vs Module vs Library(Package)
A group of lines with some name is called a Function
A group of functions saved to a file is called Module(.py file)
A group of Modules is nothing but Library or Package

Types of variables in a function
Global variable: Declared outside a function and accessible in all functions of a module
                Global keyword. You can make with this word a local variable as a global variable.
Local variable: Declared inside a function and accessible only within that function.





"""
# def func(i,j):
#     print(i/j)

# func(10,20) #0.5
# func(20,10) #2.0
# func(10) #TypeError: func() missing 1 required positional argument: 'j'
# func(20,10,40) #TypeError: func() takes 2 positional arguments but 3 were given

#Keyword arguments
# def func(i,j):
#      print(i/j)
#
# func(i=10,j=20) #0.5
# func(j=20,i=10) #0.5

#Fist positional argument followed by keyword arguments
# def wish(name,msg):
#     print( "Hello", name, msg)
# wish("Jonny", "Good morning") #Hello Jonny Good morning
# wish("Jonny", msg="Good morning")  #Hello Jonny Good morning
# wish(msg="Good morning","Jonny") #SyntaxError: positional argument follows keyword argument . Not valid
# wish(name="Jonny", "Good morning") #SyntaxError: positional argument follows keyword argument . Not valid

#Default argument
# def wish(name="Jonny,",msg="I love you"):
#     print( "Hello", name, msg)

#Before assigning default arguments to the function
# wish() #TypeError: wish() missing 2 required positional arguments: 'name' and 'msg'
#After assigning default arguments to the function
# wish() #Hello Jonny, I love you
# wish(msg="I missed you") #Hello Jonny, I missed you
# wish("Peter,") #Hello Peter, I love you

#Variable length arguments
# def sum(*n):
#     print(n)
#
# sum() #()
# sum(10,20) #(10, 20)
# sum(10,20,30) #(10, 20, 30)

# def order_pizza(size, *toppings):
#     print(f"Ordered a {size} pizza with the following toppings:{', '.join(toppings)}")
#
# order_pizza("medium") #Ordered a medium pizza with the following toppings:
#
# order_pizza("medium", "Olives", "Pepperoni", "Mushrooms") #Ordered a medium pizza with the following toppings:Olives, Pepperoni, Mushrooms

# def sum(n1,*n):
#     print(n1,n)
#
# sum(100) #100 ()
# sum(10,20) #10 (20,)
# sum(10,20,30) #10 (20, 30)

# def sum(*n,n1):
#     print(n,n1)
#
# # sum(10,20,30) # TypeError: sum() missing 1 required keyword-only argument: 'n1'
# sum(10,20,n1=30) #(10, 20) 30

#Keyword variable length arguments:
# def display(**kwargs):
#     for k,v in kwargs.items():
#         print(k, "=", v)
#     print(kwargs)
#
# display(a=10,b=20,C=30)
"""
a = 10
b = 20
C = 30
{'a': 10, 'b': 20, 'C': 30}
"""
# display(a=100,b=200,C=300)
"""
a = 100
b = 200
C = 300
{'a': 100, 'b': 200, 'C': 300}
"""

# def create_User_Profile(name,age,**additional_info):
#     profile={
#         "Name":name,
#         "Age":age
#     }
#     profile.update(additional_info) #  add additional infos to the profile
#     print("User Profile: ", profile)
#
# create_User_Profile("Jonny", 30, Location="London",Profession="Tester") #User Profile:  {'Name': 'Jonny', 'Age': 30, 'Location': 'London', 'Profession': 'Tester'}

#Types of Functions:
#1)First-order Functions:
# def func(i,j):
#      print(i/j)
#
# func(i=10,j=20) #0.5
# func(j=20.4,i=10.8) #0.5294117647058825

#High-Order Functions
# def apply_function(func, value):
#     return func(value)
# def square(num):
#     return num**2
# print(apply_function(square,100)) #10000

#First-Class Functions
# def greet(name):
#     return f"Hello, {name}!"
# greet_function=greet #Assingning function to a variable
# print(greet_function("Jonny")) #Hello, Jonny!

#Global vs local variable
# company_name="Techcorp" #Global variable
#
# def employee_details():
#     employee_name= "John Doe" #Local variable
#     print(f"Employee:{employee_name}, Company: {company_name}")
#
# def compagny_info():
#     print(f"Welcome to {company_name}!")
#     print(employee_name) # NameError: name 'employee_name' is not defined
#
# employee_details() #Employee:John Doe, Company: Techcorp
# compagny_info() #Welcome to Techcorp!

company_name="Techcorp" #Global variable

def employee_details():
    global employee_name #global variable
    employee_name= "John Doe" #Local variable
    print(f"Employee:{employee_name}, Company: {company_name}")

def compagny_info():
    print(f"Welcome to {company_name}!")
    print(employee_name) # NameError: name 'employee_name' is not defined

employee_details() #Employee:John Doe, Company: Techcorp
compagny_info() #Welcome to Techcorp!
                #John Doe





