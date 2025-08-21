"""
Functions in Python
Lambda function or Anonymous or Nameless functions:
Instant usage i.e, one time tasks
return result automatically

Syntax: lambda argument_list:expression
        arguments for HOF's --> map(), filter(), reduce()

Filter(): filter values from given sequence based on condition
syntax --> filter(function, sequence)

"""

#Square of a number
#normal function
# def square(a):
#     print(a*a)
# square(10) #100

#lambda function
# s=lambda a:a*a
# print(s(10)) #100

#Sum of 2 numbers
#normal function
# def sum(a, b):
#     print(a+b)
# sum(10,20) #30

#lambda function
# s=lambda a,b:a+b
# print(s(10,20)) #30

#find the biggest number in 2 given numbers
#normal function
# def biggest(a,b):
#     if a>b:
#         print(a)
#     else:
#         print(b)
# biggest(10,20) #20
# biggest(100,20) #100

#lambda function
# s=lambda a,b: a if a>b else b
# print(s(10,20)) #20

#filter() function
l=[0,5,10,15,20,25,30]
# def isEven(l):
#     if l%2==0:
#         return True
#     else:
#         return False
# print(list(filter(isEven,l))) #[0, 10, 20, 30]

#lambda function
# print(list(filter(lambda x:x%2==0,l))) #[0, 10, 20, 30]
# print(list(filter(lambda x:x%2!=0,l))) #[5, 15, 25]

#filter employees with salary>50000
employees=[{'name':'Alice', 'salary':60000},{'name':'Bob', 'salary':40000}]

print(list(filter(lambda emp:emp['salary']>50000, employees))) #[{'name': 'Alice', 'salary': 60000}]


































