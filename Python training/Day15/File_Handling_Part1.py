"""
File Handling in Python:
programming requirements -->store data for futur purpose---> files--> common permanent storage areas
Data Driven Testing --> Test Data --> txt, json, excel files, csv files, etc
Types of files
1) Text files --> stores character data
                File Handling in Python.txt
2) Binary files --> store binary data
                video, audio, images, etc

open a file: f= opent(filename, mode)
             mode --> what type of operation on the file (read, write, append etc.)
close a file: f.close()

various properties of a file: name, mode, closed, readable(), writable()

Write data into a file: write("str")
                        writelines(list of lines)


Read data from a file: read() --> read total data from a file
                       read(n) --> read n characters from a line
                       readline() --> read only one line
                       readlines() --> read all lines into list

context manager or with statement:
                    to close a file automatically one we perform operation we can go fo context manager

check a particular file exists or not:
1) os.path.exists(file_path)-> checks both files & directories
2) os.path.isfile(file_path)-> checks only files
3) pathlib.Path(file_path).exists() -> recommended for python 3.4+,
    checks both files & directories. we needd to import from pathlib import Path

sys Module vs os Module
1) os Module is like Windows File Explorer - we can create/delete folders, open files, and run system programs.
2) sys Module is like Python's Control Panel - It helps Python understand its environment and control script execution

"""
import pathlib
from os.path import exists

#Properties of a file:
# f=open("abc.txt", "w")
# print(f.name) #abc.txt
# print(f.mode) #w
# print(f.readable()) #False
# print(f.writable()) #True
# print(f.closed) #False
#
# f.close()
#
# print(f.closed) #True

#Write data in a file
#write mode:
# f=open("abc.txt","w")
# f.write("Learning\n")
# f.write("Python\n")
# f.write("very easy\n")

# list=["sdfj\n", "klsdfl\n", "klsdfl\n", "kjhsdkhs"]
# f.writelines(list)
# f.close()

#append mode: this mode do not override the previous data
# f=open("abc.txt","a")
# f.write("Learning\n")
# f.write("Python\n")
# f.write("very easy\n")
#
# list=["sdfj\n", "klsdfl\n", "klsdfl\n", "kjhsdkhs"]
# f.writelines(list)
# f.close()

#Read data from a file
f=open("abc.txt","r")
# print(f.read()) #read all the file
# print(f.read(10)) # Learning P. read the 10 first characters
# print(f.readline())#read the first line of the file
# print(f.readlines()) #read the lines and return it in form of list object data structure ['Learning\n', 'Python\n', 'very easy\n', 'sdfj\n', 'klsdfl\n', 'klsdfl\n', 'kjhsdkhs']
# lines=f.readlines()
# for line in lines:
#     print(line)
# last_n_lines=lines[4:10]
# for line in last_n_lines:
#     print(line)
# f.close()

#Context manager or with statement
# with open("abc.txt","w") as f:
#     f.write("File\n")
#     f.write("Handling\n")
#     f.write("Session")
#     print(f.closed) #False
# print(f.closed) #True

#check file existence
# import os
# from pathlib import Path #python 3.4+
# filepath=r"C:\Users\nordi\Documents\Pavan_Python Training\Day15\abc.txt"
#
# print(os.path.exists(filepath)) #True
# print(os.path.isfile(filepath)) #True
# print(Path(filepath).exists()) #True