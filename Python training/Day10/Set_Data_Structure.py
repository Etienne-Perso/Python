#Creation of set object
"""
duplicates are not allowed
insertion order is not preserved
indexing and slicing not supported
homogeneous and heterogeneous objects are allowed
mutable
{}

"""
# s={} #empty dict
# print(s) #{}
# print(type(s)) #<class 'dict'>

# s=set()  ##empty set, it's like casting the data into set object data structure
# print(s) #set() empty set
# print(type(s)) #<class 'set'>

# s={10,20,30,40} #elements in advance
# print(s) #{40, 10, 20, 30}
# print(type(s)) #<class 'set'>

# s={10,10.5, "Welcome", "c", True,}
# s={10,10.5, "Welcome", "c", True, 10, 10.5}
# print(s) # {True, 'Welcome', 10.5, 'c', 10} /  {True, 'c', 10.5, 'Welcome', 10} duplicates values are ignored
# print(type(s)) #<class 'set'>

# s=eval(input("Enter your set data: ")) #dynamic way
# s=set(range(11)) #type casting
# print(s) #{1,2,3,4,5} / {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
# print(type(s)) #<class 'set'>

#Functions on set
# s={10,20,30}
# print(s) #{10, 20, 30}
# s.add(40) #{40, 10, 20, 30}
# s.update([40,50,60,70]) #{70, 40, 10, 50, 20, 60, 30}
# print(s)

# s1=s.copy() #cloned object. This will create a duplicate independent new set
# print(s1)  #{10, 20, 30}
# s.add(40)
# print(s) #{40, 10, 20, 30}
# print(s1) ##{10, 20, 30}

# s.pop()) #10
# s.remove(30) #{10, 20}
# s.remove(300) # KeyError: 300
# s.discard(30) #{10, 20}
# s.discard(300) # {10, 20, 30} ignore that element
# s.clear() # set() empty set. Remove all the elements
# print(s)

#Mathematical operations
# x={10,20,30,40}
# y={30,40,50,60}

# print(x.union(y)) #{40, 10, 50, 20, 60, 30}
# print(x.intersection(y)) #{40, 30}
# print(x.difference(y)) #{10, 20}
# print(y.difference(x)) #{50, 60}
# print(x.symmetric_difference(y)) #{10, 50, 20, 60}

# print(300 in x) #False
# print(300 not in y) #True

#Set comprehension
# s={x*x for x in range(5)} #{0, 1, 4, 9, 16}
# s={2**x for x in range(5)} #{1, 2, 4, 8, 16}
# print(s)

# Indexing and slicing is not supported
x={10,20,30,40}

# print(x[0])  #TypeError: 'set' object is not subscriptable
# print(x[0:3])  #TypeError: 'set' object is not subscriptable



























