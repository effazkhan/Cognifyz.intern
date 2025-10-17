import re
input=input("enter the email address:")

#regular expression for validating an Email
pattern=r'^[\w\.-]+@[\w\.-]+\.\w+$'
 #check if the email matches the pattern
if re.match(pattern,input):
    print("valid email")
else:
    print("Invalid email")