#Creating dictionary object
"""
Dictionary represent individual objects as a key-value pairs
    ipaddress-->domain name
    phone number-->name
Duplicate keys are not allowed but duplicate values are allowed
Heterogeneous objects
Insertion order is preserved
dynamic and mutable
Indexing and slicing are not applicable
key--> gateway
"""
from linecache import updatecache

# d={} # {} empty dictionary
# d=dict() # {} empty dictionary
# d[100]="John" #adding entries to the empty dictionary d object
# d[200]="Smith"
# d[300]="Kate"
# d={100: 'John', 200: 'Smith', 300: 'Kate'} #elements in advance
# print(d) #{100: 'John', 200: 'Smith', 300: 'Kate'}
# print(type(d)) #<class 'dict'>

#Accessing data from dictionary
# d={100: 'John', 200: 'Smith', 300: 'Kate'}
# print(d[100]) #John
# print(d[300]) #Kate
# print(d[2000])  #KeyError: 2000
# if 2000 in d:
#     print(d[2000]) #this statement is ignord

# Updating data from the dictionary
# d={100: 'John', 200: 'Smith', 300: 'Kate'}
# # d[100]="Betty" #{100: 'Betty', 200: 'Smith', 300: 'Kate'}
# print(d) #{100: 'John', 200: 'Smith', 300: 'Kate'}
# d[400]="Dany" #{100: 'John', 200: 'Smith', 300: 'Kate', 400: 'Dany'}
# print(d)

# Deleting data from dictionary
# d={100: 'John', 200: 'Smith', 300: 'Kate'}
# del d[200] #{100: 'John', 300: 'Kate'}
# d.clear() #{} empty dict
# del d #NameError: name 'd' is not defined. Did you mean: 'id'?
# print(d)

#Function on dictionary
# d={100: 'John', 200: 'Smith', 300: 'Kate'}
# print(len(d)) #3
# print(d.clear()) #None
# print(d) #{}

# print(d[100]) #John
# print(d[3000]) #KeyError: 3000
# print(d.get(100)) #John
# print(d.get(10000)) #None
# print(d.get(100, "This key doesn't exist")) #John
# print(d.get(10000, "This key doesn't exist")) #This key doesn't exist
# print(d.pop(200)) #Smith, it removes this element associated with its key and returns it
# print(d.popitem()) # (300, 'Kate') it removes random element int the dictionary and returns it
# print(d.keys()) #dict_keys([100, 200, 300])
# print(d.values()) #dict_values(['John', 'Smith', 'Kate'])
# print(d.items()) #dict_items([(100, 'John'), (200, 'Smith'), (300, 'Kate')])
# d1=d.copy()
# print(d1) #{100: 'John', 200: 'Smith', 300: 'Kate'} its and independent copy of d. Any changes in d1 will not affect d and vice versa
# d.update({400:"Tina", 500:"Elisa"}) #{100: 'John', 200: 'Smith', 300: 'Kate', 400: 'Tina', 500: 'Elisa'}
# print(d)

#Dictionary comprehension
# d={x:x*x for x in range(1,6)} #{1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
# d={x:2*x for x in range(1,6)} #{1: 2, 2: 4, 3: 6, 4: 8, 5: 10}
# print(d)

#Problem
word="mississippi"
d={}
for x in word:
    d[x]=d.get(x,0)+1

for k,v in d.items():
    print(k, "occurred", v, "times")
"""
m occurred 1 times
i occurred 4 times
s occurred 4 times
p occurred 2 times        
"""







