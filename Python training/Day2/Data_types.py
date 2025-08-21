#Data types
'''
a=10 # integer
b=10.5 # float
c=True #boolean
d="A" #charater string
e="welcome" #string
f=[1,2,3,4,5] #List
g=(1,2,3,4,5) #Tuple

print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
print(type(f))
print(type(g))


#Reading user data dynamically
a=input("Enter data: ")
print(a)
print(type(a))
'''

#Type casting
'''
a=10
print(a)
print(type(a))
b=str(a)
print(b)
print(type(b))

a="10"
print(type(a))
print(type(int(a)))

a="Ten"
print(type(a))
print(type(int(a))) #ValueError: invalid literal for int() with base 10: 'Ten'
                    #<class 'str'>
'''
