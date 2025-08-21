"""
finditer(): returns match details-->object, start(), end()

sub(): replace all occurrences of a pattern in a text
\1 --> using first part of a number
\2 --> using second part of a number
\3 --> using third part of a number

subn(): same as sub() but subn() returns tuple --> (a,b)
                a --> Modified string
                b --> Number of replacements made on that string
split(): splits string based on pattern, returns me a list of Tokens (words)

^ (caret) and $ (dollar)symbols in regular expression: check position of a pattern in a string
    ^ --> match start of a string
    $ --> match end of a string

scrapping elements from a web page
the process of collecting or extracting information from web pages is called web scrapping.
in web scrapping to match ou required patterns we can use regular expressions.

"""
import re
from functools import partial
from re import finditer

# finditer()
#find all the phone numbers in a string
# text="My numbers are 9868765653 and 8907567346"
# pattern=r"\d{10}"
#
# numbers=finditer(pattern, text)
# for number in numbers:
#     print(number.group(), number.start(), number.end()) #868765653 15 25
#                                                         #8907567346 30 40

#fin all the hashtag position in a social media post
# text="Loving the #sunset and #beachvibes on this amazing trip! #travel #nature"
# pattern=r"#\w+"
# hashtags=finditer(pattern, text)
# for hash in hashtags:
#     print(hash.group(), hash.start(), hash.end()) #sunset 11 18
                                                    #beachvibes 23 34
                                                    #travel 57 64
                                                    #nature 65 72

# sub() function
#censoring bad words in application
# text="Your are full of shit"
# pattern="shit"
# clean_text=re.sub(pattern,"******",text)
# print(clean_text) #Your are full of ******

#formatting a phone numbers to a standard format (xxx) xxx-xxxx
# text="Call me at 123-568-9777 or 876-576-7877"
# pattern=r"(\d{3})-(\d{3})-(\d{4})"
# # pattern=r"\d{3}-\d{3}-\d{4}" #re.error: invalid group reference 1 at position 1
# formatted_phoneNum=re.sub(pattern, r"\1 \2-\3", text)
# print(formatted_phoneNum) # Call me at 123 568-9777 or 876 576-7877

# subn() function
#formatting a phone numbers to a standard format (xxx) xxx-xxxx
# text="Call me at 123-568-9777 or 876-576-7877"
# pattern=r"(\d{3})-(\d{3})-(\d{4})"
# formatted_phoneNum=re.subn(pattern, r"\1 \2-\3", text)
# print(formatted_phoneNum) # ('Call me at 123 568-9777 or 876 576-7877', 2)

#masking a credit card number
# text="My card are 1234-5467-8695-3425 and 9875-8741-9863-4327"
# pattern=r"\d{4}-\d{4}-\d{4}-\d{4}"
# masked_card=re.subn(pattern, "****-****-****-****", text)
# print(masked_card) #('My card are ****-****-****-**** and ****-****-****-****', 2)

#split() function
# text="Python  is    fun!"
# pattern=r"\s+"
# print(re.split(pattern, text)) #['Python', 'is', 'fun!']

# text="banana, apple, orange,  grape,   mango"
# pattern=r",\s*"
# print(re.split(pattern, text)) #['banana', 'apple', 'orange', 'grape', 'mango']
# fruits=re.split(pattern, text)
# for fruit in fruits:
#     print(fruit)

# ^ (caret) and $ (dollar)symbols in regular expression
# text1="Hello, welcome to Python!"
# text2="Welcome to Python!"
# pattern1="^Hello"
# pattern2="Python!$"
# print(bool(re.match(pattern1,text1))) #True
# print(bool(re.match(pattern1, text2))) #False
#
# print(bool(re.search(pattern2,text1)))#True
# print(bool(re.search(pattern2, text2)))#True

#validating if a string is exactly Python (noting before or after)
# pattern="^Python$"
# print(re.fullmatch(pattern, "Python").group()) #Python
# print(bool(re.fullmatch(pattern,"Python3"))) #False
# print(bool(re.fullmatch(pattern,"Learning python"))) #False

# scrapping elements from a web page
#extract email id's from a web page
# import requests
# response = requests.get("https://www.redbus.in/info/contactus")
# email_pattern=r"[a-zA-Z0-9._%=-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
# emails=re.findall(email_pattern, response.text)
# print(emails) #['press@redbus.com']

#extract phone numbers from a web page
# import requests
# response = requests.get("https://www.redbus.in/info/contactus")
# phone_pattern=r"\d{11}"
# phones=re.findall(phone_pattern, response.text)
# print(phones) #['08045672000', '08045672000']


#  extracting all url from a web page
import requests
response = requests.get("https://www.redbus.in/info/contactus")
url_pattern=r"https?://[a-zA-Z0-9./-]+"
urls=re.findall(url_pattern, response.text)
print(urls)



