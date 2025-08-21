"""
Generators in Python:
Advantages:
1) Less memory
2) Speed performance

Ex: linving in a house
1 rice bag per month
12 rice bags per 12 months
    Store issue
    Secure that rice from insects, spoiling issue

I buy only one rice bag per month
    no need of much storage space
    I don't need to secure

Key features of generators:
Generator uses the "yield" keyword to return a value and saves its state i.e, generator remembers where it left
off (using a special state machine) between successive calls, making it memory efficient.

Only the current value (and its state) is kept in memory, not the whole list of values.
Returns a generator object, which can be iterated using for loop or next()
Only the current value (and its state) is kept in memory, not the whole list of values.
"""
# def my_generator():
#     yield 1
#     yield 2
#     yield 3
#
# # print(my_generator()) #<generator object my_generator at 0x00000169A2324880>
# gen=my_generator()
# print(next(gen)) #1
# print(next(gen))#2
# print(next(gen))#3
# print(next(gen)) #error: StopIteration

#generating infinite sequence of numbers
# def infinite_counter():
#     num=1
#     while True:
#         yield num
#         num+=1
# print(infinite_counter()) #<generator object counter at 0x0000027D20724A00>
# counter=infinite_counter()
# # print(next(counter)) #1
# # print(next(counter))#2
# # print(next(counter))#3
# # print(next(counter))#4
#
# for x in counter:
#     print(x)

# generator vs collection with respective to performance and memory:
import time
import sys

#using a collection
# n=10**6 #one million numbers
# start_time=time.time()
# list=[i for i in range(n)] #all the values are stored in the memory
# end_time=time.time()
# print(f"Time taken by collection {end_time-start_time:.4f}")  #0.0703
# print(sys.getsizeof(list)) #8448728
# del list

# #Using generator
# n=10**6 #one million numbers
# start_time=time.time()
# list=(i for i in range(n)) #genertor of numbers in form of tuple data structure
# end_time=time.time()
# print(f"Time taken by generator {end_time-start_time:.4f}") # 0.0146
# print(sys.getsizeof(list)) #192