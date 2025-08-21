# Creation of a list
# list_1=[] #empty list  []  <class 'list'>
# list_1=["John", "London", 25000.12, 987654355,25000.12] #Elements in advance ['John', 'London', 25000.12, 987654355, 25000.12]
from os import remove

# list_1=eval(input("Enter your data: "))      #[10, 'JYJH', 128.23, False, 'a']   <class 'list'>
# list_1=list(range(11)) #[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# s="Learning Python is very easy"
# list_1=s.split()  #['Learning', 'Python', 'is', 'very', 'easy']   <class 'list'>
# print(list_1)
# print(type(list_1))

#Accessing elements in a list
#index
# list_1=["John", "London", 25000.12, 987654355,25000.12]
# print(list_1[1]) #London
# print(list_1[-1]) #25000.12
# # print(list_1[-10]) #IndexError: list index out of range

#slice operator
# list_1=["John", "London", 25000.12, 987654355,25000.12]
#
# print(list_1[1:5]) #['London', 25000.12, 987654355, 25000.12]
# print(list_1[-1:-5]) #[]
# print(list_1[-1:-3:-1]) #[25000.12, 987654355]

#List is mutable
# list_1=["John", "London", 25000.12, 987654355,25000.12]
# print(list_1) #['John', 'London', 25000.12, 987654355, 25000.12]
# print(id(list_1)) # 1901646827904
# list_1[0]="Smith"
# print(list_1) #['Smith', 'London', 25000.12, 987654355, 25000.12]
# print(id(list_1))# 1901646827904

#Traversing
# list_1=["John", "London", 25000.12, 987654355,25000.12]
# for x in list_1:
#     print(x)

#Functions on list
list_1=[10,20,30,40,50,20]
# print(len(list_1)) #6
# print(list_1.count(20)) #2
# list_1.append("John") #[10, 20, 30, 40, 50, 20, 'John']
# list_1.insert(2,"Smith") #[10, 20, 'Smith', 30, 40, 50, 20]
# list_1.extend([100,200]) #[10, 20, 'Smith', 30, 40, 50, 20, 100, 200]
# print(list_1)
# list_1.remove(20) #[10, 30, 40, 50, 20]
# list_1.remove(200) #ValueError: list.remove(x): x not in list
# list_1.pop() #[10, 20, 30, 40, 50]
# print(list_1.pop()) #20
# list_1.pop(2) #[10, 20, 40, 50, 20]
# print(list_1.pop(2)) #30
# print(list_1)

# list_1.reverse() #[20, 50, 40, 30, 20, 10]
# print(list_1)
# list_1.sort() #[10, 20, 20, 30, 40, 50]
# list_1.clear() #[] empty list
# print(list_1)

#Removing multiple items
# list1=[10,20,30,40,50,20,30]
# items_to_remove=[20,30,40,1000]
# for item in items_to_remove:
#     if item in list1:
#         list1.remove(item)
# print(list1) #[10, 50, 20, 30]

#Aliasing
# x=[10,20,30,40]
# y=x
# y[1]=777
# print(x) #[10, 777, 30, 40]
# print(y) #[10, 777, 30, 40]

#Clonning
# x=[10,20,30,40]
# #y=x[:]
# y=x.copy()
# y[1]=777
# print(x) #[10, 20, 30, 40]
# print(y) #[10, 777, 30, 40]

#Operators
# x=[10,20,30,40]
# y=[100,200]
# print(x+y) #[10, 20, 30, 40, 100, 200]
# print(x*2) #[10, 20, 30, 40, 10, 20, 30, 40]
# print(10 in x) #True
# print(100 not in x)  #True
# print(100 in y)  #True
# print(1000 not in y)  #True

#Nested list
# x=[10,[20,30],[40,50,60]]
#
# print(x[1]) #[20, 30]
# print(x[1][0]) #20
# print(x[2]) #[40, 50, 60]
# print(x[2][2])#60

# List comprehension
# list_1=[x*x for x in range(11) if x%2==0]
# print(list_1) #[0, 4, 16, 36, 64, 100]
# list_1=[x*x for x in range(11)]
# print(list_1) #[0, 1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

words=["Bastista", "Bigshow", "Johnny", "Satan"]
list_1=[word[0] for word in words]
print(list_1) #['B', 'B', 'J', 'S']







