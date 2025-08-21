"""
Declarative mechanisms for strings following certain pattern
        --> Censoring a bad word in a chat application
        --> Validating vehicle registration number
        --> Validation frameworks
        --> Pattern matching applications
        --> Digital cicuits, etc.

re module

Character classes: used to search a group of characters

Quantifiers: specify number pf occurrences of a match

match(): checks if a string starts with a pattern("motif particulier"). Returns a match object if found, otherwise None.
fullmatch(): check if the entire string matches the pattern. Returns a match object if fully matched otherwise None
search(): finds the first occurrence of a pattern in string. Returns a Match object if found, otherwise None.
findall():finds all matches of s pattern in a string. Returns a list of matches, or an empty list if none are found.
         text= "My name is jonny and my gmail address are john123@gmail.com and jhony1244@gmail.com"
         extract gmails
"""
import re
from re import fullmatch, search, findall

#match()
#check if a file starts with a letter
# filename="Report2025.pdf"
# pattern="[a-zA-Z]"
# match=re.match(pattern, filename)
# if match:
#     print("Valid file name : ", match.group()) #R
# else:
#     print("Invalid file name, it should start with a letter")


#check if a username starts with a character

# username="KMJ123"
# pattern="[a-zA-Z]"
# match=re.match(pattern, username)
# print(match) #<re.Match object; span=(0, 1), match='K'>
# print(match.group()) #K

# username="1KMJ123"
# match=re.match(pattern, username)
# # print(match.group()) #AttributeError: 'NoneType' object has no attribute 'group'
# print(match) #None

#fullmatch() function
#validating a 10 digits phone number
# phone_num="9487656438"
# pattern=r"\d{10}" #"\\d{10}"
# match=re.fullmatch(pattern, phone_num)
# print(match) #<re.Match object; span=(0, 10), match='9487656438'>
# if match:
#     print("The 10 digits phone number fully matches")
# else:
#     print("Invalid phone number, it must have 10 digits. No less, No more")

# Validating vehicle registration number
# vehicle_num="TN12TY2000"
# pattern="[A-Z]{2}[0-9]{2}[A-Z]{2}[0-9]{4}"
#
# match=fullmatch(pattern, vehicle_num)
# if match:
#     print(match.group()) #TN12TY2000
# else:
#     print("None") #None

# search() function
# email="gigboss1234@gmail.com"
# pattern="@gmail.com"
# match=search(pattern, email)
# if match:
#     print(match.start()) #index 11
#     print(match.group()) #@gmail.com
# else:
#     print("Not a gmail address")

#checking if a url contains "HTTPS"
# url="https://www.redbus.com"
# pattern="https"
# match=search(pattern, url)
# if match:
#     print(match.start()) #0
#     print(match.group()) #https
# else:
#     print("Not a secure url!!!") #Not a secure url!!!

# findall() function
#extracting gmails addresses
# text="My name is jonny and my gmail address are John123@gmail.com and jhony1244@gmail.com"
# pattern="[a-zA-Z0-9.+_%-]+@[a-z]{5}.[a-z]{3}"
# emails=findall(pattern, text)
# print(emails) #['John123@gmail.com', 'jhony1244@gmail.com']
# for email in emails:
#     print(email) #John123@gmail.com
#                  #jhony1244@gmail.com

#extracting all the dates in a string
# text="The project starts in 20/03/2025 and it will end by 20/03/2030"
# pattern=r"\d{2}/\d{2}/\d{4}"
# dates=findall(pattern, text)
# print(dates) #['20/03/2025', '20/03/2030']
