#range function()
'''
print(list(range(10)))          #[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(list(range(5,10)))        #[5, 6, 7, 8, 9]
print(list(range(5,10,1)))      #[5, 6, 7, 8, 9]
print(list(range(1,10,2)))      #[1, 3, 5, 7, 9]
print(list(range(10,1,-1)))     #[10, 9, 8, 7, 6, 5, 4, 3, 2]
print(list(range(-10,-5)))      #[-10, -9, -8, -7, -6]
print(list(range(10,1,1)))      #[]
print(list(range(10,15,-1)))    #[]
'''
#for loop
'''
#printing the numbers from 1 to 10
for x in range(1,11):
    print(x)

#printing even numbers
for x in range(2,21,2):
    print(x)

#printing odd numbers
for x in range(1,22,2):
    print(x)

s="Sukuna Leone"
for x in s:
    print(x)

for x in range(10):
    print("Hello student, how are you doing?")

# Nested for loop
for x in range(1,6):
    for y in range(1,6):
        print(f"{x} x {y}= {x * y}", end="\t")
    print()


#Tranfer statements: break, continue, pass
cart=[10,20,600,60,70]
for x in cart:
    if x>500:
        print("To make this order, insurance must be required")
        break  #go out the loop and skip all the following elements
    print(x)

cart=[10,20,600,60,70]
for x in cart:
    if x>500:
        print("To make this order, insurance must be required")
        continue  #skip the element which matches with if condition
    print(x)

cart=[10,20,600,60,70]
for x in cart:
    if x>500:
        print("To make this order, insurance must be required")
        pass  #empty statement. Won't do anything. It's a keyword
    print(x)
 '''
cart=[10,20,600,60,70]
for x in cart:
    if x>500:
        print("To make this order, insurance must be required")
        break  #if the loop is broken then the else block will not be executed
    print(x)
else:
    print("Congratulations... all items have been successfully processed")



