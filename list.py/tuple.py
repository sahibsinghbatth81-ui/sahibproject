a=(5,'ayaan',25.10,True)
print(a[0])
#print specific elemt in a range
#synatax=tuple_var_name{start:stop]
#print 1st 3 element of a tuple
print(a[0:3])
#print last 2 elements
print(a[-2:])
#print all elements after 2nnd element
print(a[2:])
b=(25,'new tuple','python')
c=a+b
print("New tuple after concatination",c)