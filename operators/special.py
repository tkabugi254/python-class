# Identity operstors are usedto compare the memory locations of two objects.
a=[1,2,3]
b=a
c=[1,2,3]

# IS operator- It returns Ttue if both operants refer to the same **objects In memory . E.g=>this will return True if the value of a and the value of b refer to the same object in memory.
# IS NOT operator - It returns true if both operants do not refer to the same object in the memory. E.g a is not c=> this will return True if the value of a and the vaue of c do not refer to the same object in the memory
print(a is b)
print(a is c)
print(a is not c)
print(b is c)

x1=5
y1=5
x2='Hello'
y2='Hello'
x3=[1,2,3]
y3=[1,2,3]

print(x1 is not y1)
print(x2 is y2)
print(x3 is y3)

#membership operators is used to test whether a value is present in a sequence(like a string, list set or a dictionary  ) or not
#  In operator returns true is the value is found in the sequence E.g A in banana => this will return true because character a iis found in string banana
# Not i operator -it returns True if a value is not found in the sequence . E,g 'x' not in 'banana' => this will return true True if X is not found in the string 'banana'


