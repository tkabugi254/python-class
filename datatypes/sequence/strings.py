# Arrays of bytes representing unicode characters. A character is a string of length one .Strings can be created using single code double codes or even tripple code.
# 'this is a string'
# "this is a string"
# """this is a string"""

s="Welcome to the world of python programming!"
print(s)

s2='This is a single quote string.'
print(s2)

s3='''This is a multi-line string.
It can span multiple lines
This is the third line'''
print(s3)

s4="""This is another multi-line string.
It can also span multiple lines."""
print(s4)

# String breakes using breakers and escaping characters 
single_quotes= 'This is a string with a single quote: \'hello!\''
print(single_quotes)

double_quotes="This is a string with double quotes:\"Hello!\""
print(double_quotes)

single_quotes_in_double="This string contains a single quote:'hello!'"
print(single_quotes_in_double)

# breakers
new_string= "This is a that \n\nbreaks into a new line."
print(new_string)

tabbed_string="This string contais a tab character:\t\tHello!"
print(tabbed_string)

# string concatenation- Joining two or more character strings to create a new combined string.
name="Rita"
sms="Hello,"+name+"! Welcome to Python programming"
print(sms)

first_name= "Alice"
last_name="Smith"
full_name= first_name+ " "+last_name
print(full_name)

#string concetenation using f-strings
student="John"
greeting="Goodmorning"
print(greeting+","+ student + "! Welcome to python programing.")
print(f"{greeting},{student}! \nWelcome to python programming.")

name="John Doe"
age= 18
print(f"My name is {name} and I am {age+2} years old.")

#indexing
sentence="Python programming is fun!"
print(sentence[0]) #P
print(sentence[1]) #y
print(sentence[2]) #t
print(sentence[3]) #h
print(sentence[4]) #o
print(sentence[5]) #n
print(sentence[6]) #

print(sentence[-1])

# Lists- a built in data structure that can hold an ordered collection of items. It is like an array in other languages.
# Characteristics
#  Ordered:It maintain the specific order in which items are added
# Mutable You can add, chang, or even remoove items after the lists are created
#  Heterogeneous: A single list can contain diffrent data types, such as integers, strings, booleans, or even other lists
# Allows duplicates: Items are indexed, so multiple items can have same value but diffrent indexes

