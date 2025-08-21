"""
seek and tell methods
seek--> move cursor to a specific location or index
tell--> return where the location or index of cursor is
by default first character will be having 0 as an index number

to avoid redundant processing --> efficiently reading files
log monitoring, downloads, video streaming, file-based API's

different modes of handling files:
1) Text files: r,w,a,r+,w+,a+
2) Binary files:  rb,wb,ab,r+b,w+b,a+b

Zipping and Unzipping:
why we need to zip:
1)To save memory by reducing size
2)Transfer the file quickly
3)Improve performance

zipfile Module --> ZipFile Class

Types of compression:
1)ZIP_DEFLATED --> with compression
2)ZIP_STORED --> without compression --> default value for compression parameter

Get information of a file:
atime, ctime, mtime --> Unix Epoch time (January & 1970)



"""
from zipfile import ZipFile

#seek and tell methods
# f=open("abc.txt","r")
# print(f.tell()) #0
# f.read(2)
# print(f.tell()) #2
# f.seek(0)
# print(f.tell()) #0
# f.close()

#Binary files handling

# f1=open("test.jpeg", "rb") # if we want to read the file, it must exist
# print(f1.read())
# bytes=f1.read()
# print(bytes)
# f2=open("test1.jpeg", "wb+") # if we want to write a file. By default, if file doesn't exist. It will be created automatically
# f2.write(bytes)
# print(f2.read())
# f1.close()
# f2.close()

# Zipping & unzipping
# with open("abcd.txt", "w") as f:
#     f.write("This is a file zipping concept\n"*100)

from zipfile import ZipFile, ZIP_STORED, ZIP_DEFLATED

#No compression
# with ZipFile("no_compression.zip", "w", compression=ZIP_STORED) as f:
#     f.write("abcd.txt")

#with compression
# with ZipFile("with_compression.zip", "w", compression=ZIP_DEFLATED) as f:
#     f.write("abcd.txt")

#Unzipping
# with ZipFile("with_compression.zip", "r") as f:
#     print(f.namelist()) #['abcd.txt']
#     f.extractall("Unzipped folder") #extracting all the files from the zipped directory to Unzipped folder
#     f.extract("specific file_name", "Unzipped folder") #extracting a specific file from the zipped directory to Unzipped folder

#Working on directories
import os

# print(os.getcwd()) #C:\Users\nordi\Documents\Pavan_Python Training\Day16
# print(os.path.dirname(os.getcwd())) #C:\Users\nordi\Documents\Pavan_Python Training
# os.mkdir("sub_directory")
# os.makedirs("sub1/sub2/sub")
# os.rmdir("sub1/sub2/sub")
# os.removedirs("sub1/sub2")
# os.remove("sub_directory/abc.txt")
# os.rename("sub_directory", "renamed_directory")
# print(os.listdir(os.getcwd())) #['abcd.txt', 'File_Handling_Part2.py', 'no_compression.zip', 'renamed_directory', 'test.jpeg', 'test1.jpeg', 'Unzipped folder', 'with_compression.zip']
# print(os.listdir(".")) #['abcd.txt', 'File_Handling_Part2.py', 'no_compression.zip', 'renamed_directory', 'test.jpeg', 'test1.jpeg', 'Unzipped folder', 'with_compression.zip']

# for root, dirs, files in os.walk("."):
#     print("Root:", root, "Dirs:", dirs, "Files:", files)

#get information from a file
import os, time
stat = os.stat("abcd.txt")
print(stat.st_size) #3200 in bytes
print(time.ctime(stat.st_mtime)) #Tue May 27 11:32:16 2025
print(time.ctime(stat.st_atime)) #Tue May 27 11:44:38 2025
print(time.ctime(stat.st_ctime)) #Tue May 27 11:31:10 2025





