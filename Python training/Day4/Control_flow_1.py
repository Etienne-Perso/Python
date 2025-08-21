#Simple if
'''
a=10
if a<5:
    print("a is greater than 5")


name=input("Enter your name: ")
if name=="John":
    print("Hello "+name+", how are you doing!!!")

#if else
name=input("Enter your name: ")
if name=="John":
    print("Hello "+name+", how are you doing!!!")
else:
    print("Hello guest, welcome to our platform")

y=4
if y%2==0:
    print(str(y)+": is an even number")
else:
    print(str(y)+": is an odd number")


#if elif else
marks=75
if marks>=90:
    print("A Grade")
elif marks>=80:
    print("B Grade")
elif marks>=70:
    print("C Grade")
else :
    print("Failed")

name=input("Enter your name: ")
if name=="John":
    print("Hello "+name+", how are you doing!!!")
elif name=="Emily":
    print("Hello "+name+", how are you doing!!!")
elif name=="Smith":
    print("Hello "+name+", how are you doing!!!")
elif name=="Scott":
    print("Hello "+name+", how are you doing!!!")
else:
    print("Hello guest, welcome to our platform")

brand=input("Enter your favourite brand: ")
if brand=="RC":
    print("It is a children's brand")
elif brand=="KF":
    print("It is not having that much kick")
elif brand=="BC":
    print("Buy one and get one for free")
else:
    print(brand + ": is not recommended")

num= int(input("Enter any number: "))
if num>0:
    if num%2==0:
        print("Positive and even number")
    else:
        print("Positive and odd number")
elif num<0:
    print("Negative number")
else:
    print("Zero number")


#While loop
#print numbers from 1 to 10 using while loop

i=1             #initialization
while i<=10:    #condition      #1,2,3...10
    print(i)                    #1,2,3...10
    i=i+1       #incrementation #2,3,4...11

#print numbers from 10 to 1 using while loop
i=10            #initialization
while i>=1:     #condition      #10,9,8...2,1
    print(i)                    #10,9,8...2,1
    i-=1        #decrementation #9,8,7...1,0

#pogram to prompt user to enter certain name until entering John

name=""              #starting point
while name!="John":  #condition
    name=input("Enter your name: ")

print("Thanks for your confirmation")
'''














