#String data type
'''
#s=""
#s=''
#s=str()
#s="w"
#s='w'
#s="welcome"
#s="123"
s='123'
print(type(s)) #<class 'str'>
print(s)


#Multi line string literals ''' ''' or """  """
#s="Welcome to python programming"
#print(s) #Welcome to python programming
'''
#s='''Welcome to
#python
#programming'''
'''
s="""Welcome to 
python 
programming"""

#s="Welcome to "python" programming" not allowed
#s='Welcome to 'python' programming' not allowed
#s="Welcome to 'python' programming" #Welcome to 'python' programming
#s='Welcome to "python" programming' #Welcome to "python" programming
s="""Welcome to 'python' "programming\"""" #Welcome to 'python' "programming"
print(s)

#Accessing characters inside string
#Index
s="welcome"
print(s[0])  #w
print(s[4])  #o
print(s[-3]) #o
print(s[5])  #m
print(s[-5]) #l
#print(s[10]) #IndexError: string index out of range
print(s[-8]) #IndexError: string index out of range
'''

#Slice operator
s="Learning Python is very very easy!!!"
print(s[1:7:1]) #earnin
print(s[1:7:])  #earnin
print(s[1:7:2]) #eri
print(s[:7])    #Learnin
print(s[7:])    #g Python is very very easy!!!
print(s[::])    # print(s): Learning Python is very very easy!!!
print(s[0:1000:1]) #Learning Python is very very easy!!!
print(s[::-1])  #!!!ysae yrev yrev si nohtyP gninraeL
print(s[3:7:-1])#nothing is printed
print(s[7:3:1]) #nothing is printed
print(s[7:7:1]) #nothing is printed
print(s[7:7:-1]) #nothing is printed










