#Creation of tuple

# t=() #empty typle
# print(t) #()
# print(type(t)) #<class 'tuple'>
# t=(10)
# print(t) #10
# print(type(t)) #<class 'int'>
# t=(10,)
# print(t) #(10,)
# print(type(t)) #<class 'tuple'>

# t=10,              #paranthesises are optional
# print(t) #(10,)
# print(type(t)) #<class 'tuple'>

# t=(10, 10.98, "Welcome", 10+6j, True, "c")
# print(t) #(10, 10.98, 'Welcome', (10+6j), True, 'c')
# print(type(t)) #<class 'tuple'>

# t = 10, 10.98, "Welcome", 10 + 6j, True, "c"
# print(t) #(10, 10.98, 'Welcome', (10+6j), True, 'c')
# print(type(t)) #<class 'tuple'>

# t=tuple(range(11))  #type casting into tuple data structure
# print(t) #(0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

# t=eval(input("Enter your Tuple data: ")) #dynamic way
# print(t) #(1, 2, 3, 'Welcome', 'c')
# print(type(t)) #<class 'tuple'>

# t="Learning python is easy"
# tt=tuple(t.split())
# print(tt) #('Learning', 'python', 'is', 'easy')
# print(type(tt)) #<class 'tuple'>

#Access data in tuple
# t=(10,20,30,40,50,60)
#Index
# print(t[0]) #10
# print(t[2]) #30
# print(t[-1]) #60
# print(t[10]) #IndexError: tuple index out of range

#Slice operator
# print(t[2:5]) #(30, 40, 50)
# print(t[2:500]) #(30, 40, 50, 60)
# print(t[::-1]) #(60, 50, 40, 30, 20, 10)

# t[0]=777 #TypeError: 'tuple' object does not support item assignment. Tuple is read only version of List

#Operators
# t1=(10,20,30)
# t2=(40,50,60)
#
# print(t1+t2) #c, 60)
# print(t2*2) #(40, 50, 60, 40, 50, 60)
#
# print('a' in t1) #False
# print(10 in t2) #False
# print(10 not in t2) #True

#Functions on tuple
# t=(10, 20, 30, 20, 40, 50,20)
# print(len(t))#7
# print(t.count(20)) #3
# print(t.index(20)) #1
# print(t.index(200)) #ValueError: tuple.index(x): x not in tuple
# print(sorted(t)) #[10, 20, 20, 20, 30, 40, 50] Ascending order
# print(tuple(sorted(t))) #(10, 20, 20, 20, 30, 40, 50) type casting list into tuple
#
# print(tuple(sorted(t,reverse=True))) #(50, 40, 30, 20, 20, 20, 10) Descending order
# print(min(t)) #10
# print(max(t)) #50

#Packing and Unpacking Tuple
# a=10
# b=20
# t=a,b  #Packing
# print(t) #(10, 20)
#
# t=(10,20,30)
# a,b,c=t #Unpacking
# print(a)
# print(b)
# print(c)
# a,b=t #ValueError: too many values to unpack (expected 2)
# a,b,c,d=t #ValueError: not enough values to unpack (expected 4, got 3)

# Tuple comprehension
#is not supported in python
t=(x**2 for x in range(1,6))
print(t) #<generator object <genexpr> at 0x0000021D80C3C380>
print(type(t)) #<class 'generator'>












