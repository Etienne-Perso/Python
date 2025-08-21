"""
Decorators in python:
prerequisites for decorators:
In python everything is treated as an object
Function aliasing --> giving another reference name
Nested functions --> a function inside another function as a return value --> function can return another function as an argument --> fucntion can be passed as an argument to another function.

Decorators: a decorator is a function that takes another function as input, adds extra functionality,
            and returns modified function without changing its original code.

inner function --> wrapper function

decorator chaining:
it means applying multiple decorators to the same function, where each decorator enhance or
modifies the function is some way.


"""
from Day3.Operators import result


#Calling the function without decorator
# def decor(func):
#     def inner(name):
#         if name =="Botros":
#             print("Hello", name, "Bad morning")
#         else:
#             func(name)
#     return inner
#
# def wish(name):
#     print("Hello", name, "Good morning")
#
# decoration_function=decor(wish)
#
# wish("Botros")#Hello Botros Good morning
# decoration_function("Botros") #Hello Botros Bad morning #inner(name)
# decoration_function("John") #Hello John Good morning

# wish("Jonny") #Hello Jonny Good morning
# wish("Kate") #Hello Kate Good morning
# wish("Julie") #Hello Julie Good morning

#Calling the function with decorator

# def decor(func):
#     def inner(name):
#         if name =="Botros":
#             print("Hello", name, "Bad morning")
#         else:
#             func(name)
#     return inner
#
# @decor #decorator function
# def wish(name):
#     print("Hello", name, "Good morning")
#
# wish("Botros") #Hello Botros Bad morning
# wish("Julie") #Hello Julie Good morning

#division
# def division(a,b):
#     print(a/b)
#
# division(10,0) #ZeroDivisionError: division by zero
#
# def smart_division(func):
#     def wrapper(x,y):
#         if y==0:
#             print("OOPS, it's not possible to divide by zero")
#         else:
#             func(x,y)
#     return  wrapper
#
# @smart_division
# def division(a,b):
#      print(a/b)
#
# division(10,0) #OOPS, it's not possible to divide by zero
# division(10,20) #0.5

#Authentication of API's
# def auth(func):
#     def wrapper(user):
#         if user.get("is_authenticated"):
#             return func(user)
#         else:
#             return "Access denied. Please log in first!!!"
#     return wrapper
#
# @auth #decorator function
# def view_dashboard(user):
#     return f"Welcome {user["name"]}!, You have access to the dashboard."

# #No controlling the authentication with a decor function
# user1={"name":"Alice", "is_authenticated":True}
# user2={"name":"Bob", "is_authenticated":False}
# print(view_dashboard(user1)) #Welcome Alice!, You have access to the dashboard.
# print(view_dashboard(user2))# Welcome Bob!, You have access to the dashboard.

#Controlling the authentication with a decor function
# user1={"name":"Alice", "is_authenticated":True}
# user2={"name":"Bob", "is_authenticated":False}
# print(view_dashboard(user1)) #Welcome Alice!, You have access to the dashboard.
# print(view_dashboard(user2)) #Access denied. Please log in first

#Email notification:
# def email_notification(func):
#     def wrapper():
#         print("Sending email")
#         result=func()
#         return result
#     return wrapper
#
# @email_notification
# def generate_report():
#     print("Generating Report")
#     return "Report is ready!"
#
# #Without decor function
# # print(generate_report()) #Generating Report
#                            #Report is ready!
#
# #With decor function
# print(generate_report()) #Sending email
#                          #Generating Report
#                          #Report is ready!

#decorator chaining:
# def check_stock(func):
#     def wrapper():
#         print("Stock checked: Items available")
#         func()
#     return wrapper
#
# def process_payment(func):
#     def wrapper():
#         print("Payment process successfully")
#         func()
#     return wrapper
# def generate_invoice(func):
#     def wrapper():
#         print("Invoice generated")
#         func()
#     return wrapper
# @check_stock
# @process_payment
# @generate_invoice
# def place_order():
#     print("Order placed successfully")

#without decorators
# place_order()#Order placed successfully

#wit multiple decorators (chaining decorators)
# place_order() #Stock checked: Items available
              # Payment process successfully
              # Invoice generated
              # Order placed successfully










