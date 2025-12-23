# 2 Ways to implement list
# 1] using list []
a=[1,2,3,4,5]
print(dir(a))
print(type(a))
print(a)

# 2] using list() method
b=list()
print(dir(b))
b.append(1)
b.append(2)
b.append(3)
b.append(4)
b.append(5)
print(b)


# Small programs : I will be using same variable as the function


# 1] Append Obeject to the end of the list /can store multiple data types here in list
print(b.append.__doc__) 
append=[]
append.append("the is string")
append.append(1)
print("This is append program example: ",append)


# 2] Insert the list element specific location (first element is location,secound is value)
print("insert(): ",b.insert.__doc__) 
insert=[1,2,3]
insert.insert(0,5)
insert.insert(4,"hello world!")
print("Insert Output: ",insert)

# 3] Sort the existing list elements
sort=[1,3,5,4,2]
print("Sort(): ",sort.__doc__)
sort.sort()
print("Sort Output: ",sort)

# 4] Reverse the list
reverse=[1,3,5,4,2,"string"]
print("reverse(): ",reverse.__doc__)
reverse.reverse()
print("Reverse Output: ",reverse)

# 5] Return the number of items in a container
a=[1,2,3,3]
print(len.__doc__)
len(a)
print(a)

