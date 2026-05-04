# Abuilt in datatypes used to store a collection of unique items in a single variable. It has a mutable and  unordered collection of elements
# Characteristics
# It has unique elements and sequence duplicate values and elements are removed
# Unordered items do not have a defined order, they will appear difrently every time they are used.
# Unidexed- you cannot access items using an index
# Mutible-you can add or remove elements/items
# Hashable - anly mutable types like strings , numbers or tuples can be added as elemets. You cannot put a lis or another set inside a set.
# empty dictionary
items={}
empty_set= set()
print(type(items))
print(type(empty_set))

# set of unique items
items= {1,2,3,4,5}
print(type(items))

# set of unique items
fruits= set(['apple','banana','banana','cherry'])
print(fruits)

# Set of unique items
mixed_set= {1,'hello',3.14,True,False,None}
print(mixed_set)

# Set of unique items
nested_set= {1,2,(3,4),5,6,(True,False,('Nested','Set'))}
print(nested_set)

items={1,2,3,3,3,4,4,5}
print(items)
