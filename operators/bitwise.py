#  they act on operants as if they were streams of binary digits. They work bit by bit hence name bitwise
a=5 #In binary: 0101
b=3
c=0 

# Bitwise AND(&) - it returns 1 only if both bits are 1. E.g a & b => this will return 1 if only the value of  a and the value b are equal to 1
print(a&b)
print(a&c)

# bitwise OR(|)- it returns 1 if at least one of the bits is 1 . E.g a | b => this will return 1 if only the value of a or b is equals to 1
print (a | b)
print (a | b)
print (b| c )

print(True| True)
print(True | False)
print(False | False)