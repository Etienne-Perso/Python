#Mathematical operations
# + --> concatenation operator --> compulsory both arguments must be string data type
# * --> repetition operator    --> one argument must be string and the other must be an integer
# s1="Welcome"
# s2=" to Python programming"
# s3=s1+s2
# # print(s3) #Welcome to python programming
#
# s4=s1*10
# print(s4) #WelcomeWelcomeWelcomeWelcomeWelcomeWelcomeWelcomeWelcomeWelcomeWelcome

#x=s1+2
#print(x) #TypeError: can only concatenate str (not "int") to str

# y=s1*s2
# print(y) #TypeError: can't multiply sequence by non-int of type 'str'

#len(): count number of characters in a string and returns the value
# print(len(s2)) #22
# print(len(s1)) #7

# Membership operators: in/not in ---> returns boolean value
# print("a" in s2)     #True
# print("a" not in s2) #False
# print("Python" in s2)#True
# print("Java" in s2)  #False
# print("Java" not in s2) #True

#Remove spaces in string rstrip(), lstrip() and strip()
# s=" Hello "
# print(s.rstrip()) # Hello
# print(s.lstrip()) #Hello
# print(s.strip())  #Hello

# Comparison of strings
#Lexicographically --> ASCII Code
# print(ord("J")) #74 ASCII code
# print(ord("*")) #42
# print(ord("~")) #126

# print(chr(74)) #J
# print(chr(42)) #*
# print(chr(61)) #=

# s1="John"
# s2="Julia"
#
# print(ord("o")) #111
# print(ord("u")) #117
#
# print(s1<s2) #True
# print(s1>s2) #False
# print(s1==s2)#False

#Find substring in string
# s="Python is very very simple"
# print(s.find("very")) #10 (index of first occurrence)
# print(s.index("very"))#10 (index of first occurrence)
#
# print(s.rfind("very")) #15 (index of last occurrence)
# print(s.rindex("very"))#15 (index of last occurrence)

# print(s.find("java")) #-1 (if not found)
# print(s.index("java"))#10 (index of first occurrence) #ValueError: substring not found

# print(s.find("very",8, 15)) #10
#
# print(s.find("very",18, 20)) #-1

#counting number of occurrence of a substring in a string
# print(s.count("very")) #2
# print(s.count("java")) #0

#Replace substring in string
# s="Python is very difficult"
# s.replace("difficult", "easy")
# print(s) # Python is very difficult
# s1=s.replace("difficult", "easy")
# print(s1) #modified string -->Python is very easy
# print(s)  #original string -->Python is very difficult

#Splitting and joining string
#split()

# s="21-05-2025"
# l=s.split("-") #the method split return a list data type
# print(l) #['21', '05', '2025']
# s="Learning Python is very easy"
# l=s.split()
# print(l) #['Learning', 'Python', 'is', 'very', 'easy'] --> space is the default separator

#join()
# l=['Learning', 'Python', 'is', 'very', 'easy']
# s="-".join(l)
# print(s) #Learning-Python-is-very-easy

# l=['21', '05', '2025']
# s="-".join(l) #21-05-2025
# s="/".join(l) #21/05/2025
# s=" ".join(l) #21 05 2025
# s="".join(l) #21052025
# print(s)

#Chanching case
# s="learning Python is very easy"
# print(s.upper()) #LEARNING PYTHON IS VERY EASY
# print(s.lower()) #learning python is very easy
# print(s.swapcase()) #LEARNING pYTHON IS VERY EASY
# print(s.title()) #Learning Python Is Very Easy
# print(s.capitalize()) #Learning python is very easy

#Check type of character inside of string
# print('jsdh123'.isalnum()) #True
# print("ksjdhfkjhs".isalpha()) #True
# print("1234".isdigit())  #True
# print("hsdfh".islower()) #True
# print("HGFFG".isupper()) #True
# print("THIS IS NOT TITLE".istitle()) #False
# print("This Is Title".istitle()) #True
# print(' '.isspace()) #True

#String formatting
name="John"
salary=25000
location="London"

# print("My name is John, I have a salary of 25000, located in London")

# print(f"My name is {name}, I have a salary of {salary}, located in {location}") #My name is John, I have a salary of 25000, located in London
# print("My name is {}, I have a salary of {}, located in {}".format(name,salary,location)) #My name is John, I have a salary of 25000, located in London
# print("My name is {0}, I have a salary of {1}, located in {2}".format(name,salary,location))
# print("My name is {x}, I have a salary of {y}, located in {z}".format(x=name,y=salary,z=location))
print("My name is {x}, I have a salary of {y}, located in {z}".format(z=location, y=salary, x=name))

