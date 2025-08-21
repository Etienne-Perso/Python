#Arithmetic operators
'''
a=10
b=2
print(a+b) #12
print(a-b) #8
print(a*b) #20
print(a/b) #5.0 always gives a float value
print(a//b)#5     if both are int then the result is int,
                # if at least one of them is float then the result is float too
print(a%b) #0
print(a**b)#100
'''

#Relation or comparison operators and equality operators
'''
a=10
b=2

print(a<b) #false
print(a<=b)#false
print(a>b) #true
print(a>=b)#true
print(a==b)#false
print(a!=b) #true

print(20<30<40<50>60)     #false
print(20==30==40==50!=60) #false
'''
#Logical operators
#boolean data
'''
a=True
b=False

print(a and b) #false
print (a or b) #true
print(not b)   #true

#non boolean data types

print("example" and "examplesoft") #examplesoft
print("" and "examplesoft") #""
print("example" or "examplesoft")#example
print("" or "examplesoft") #examplesoft
print(not "example") #False

#Assignement operator
a=10
b=20

#a=a+20
#b=b-10
a+=20
b-=10
print(a)
print(b)

#Ternary or conditional operator
a="John" if 10<5 else "Emma"
print(a)

#Special operators
#Identity or address
a=100
b=100
print(id(a)) #140707304723992
print(id(b)) #140707304723992
print(a is b)
print(a is not b)

#Membership
a=[1,2,3,4,5]
print(10 in a)
print(1 in a)
'''
#Precedence operators PEMDAS PEDMAS
result=3+6*(5**2)/10-4
print(result)



