# How to create empty tuple
t1 =()
print(t1)

# creating tuple with single item
t2 = ('hello',)
print(t2)
print(type(t2))

# homo
t3 = (1,2,3,4,5)
print(t3)

# hetero
t4 = (1,2.5,True,[1,2,3])
print(t4)

# tuple
t5 = (1,2,3,(4,5))
print(t5)

# using type conversion
t6 = tuple('hello')
print(t6)

# Accessing items in Tuples
# Indexing
# Slicing

print(t3)

# extract 4 from the tuple
print(t3[3])
# extract 3,4,5
print(t3[2:])

print(t5)
t5[-1][0]
