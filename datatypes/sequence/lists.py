# A list is a built in data structure that can hold ordered collection of items, It is like Array in other languages.
# Characteristics of lists
# 1.It is ordered- it maintains the spesific order in which items are added.
# 2.Its mutable in nature - You  can add change and even remove items after the list has been created
# 3. Its Heterogenous - it can contain multiple data types. A list can contain diff data types strings, integous and even other lists called nested lists.
# 4.It allows duplicates - Items are idexed so multiple items can have the same value but diffrent indexes.

empty_list=[]
print(empty_list)

numbers=[1,2,3,4,]
print(numbers)

fruits=['apple','banana','cherry']
print(fruits)

mixed_list=[1,'hello',3.14,True,False,None]
print(mixed_list)

nested_list =[1,2,[3,4],5]
print(nested_list)

# Accessing list elements using indexing
numbers = [100,20,30,40,50]
print(numbers[0])
print(numbers[1])
print(numbers[2])
print(numbers[3])
print(numbers[4])

mixed_nested_list=[1,"hello",4,[5,6,"world"],True,[7,8,[9,10]]]
print(mixed_nested_list[0])
print(mixed_nested_list[3][1])
print(mixed_nested_list[3][2])

# changing list element using indexing
numbers = [10,20,30,40,50]
numbers[0] = 100
numbers[4]= 500
numbers[-2]= 400
print(numbers)

# List slicing it is extracting a potion of a list or any other potion of a list by specifing a range of indixes
numbers= [10,20,30,40,50]
print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])

