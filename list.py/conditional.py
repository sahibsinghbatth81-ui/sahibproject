a=int(input(""))
b=int(input(""))
c=int(input(""))
if(a%3==0 and a%5==0) and (b%3==0 and b%5==0)and (c%3==0 and a%5==0):
    print("all are div by both 3 and 5")
elif(a%3==0 and a%5==0):
    print("a is div by 3 and 5")
elif(b%3==0 and b%5==0):
    print("b is div by 3 and 5") 
elif(c%3==0 and c%5==0):
   print ("c is div by 3 and 5")  
elif(a%3==0 and a%5==0)and (b%3==0 and b%5==0):
    print("a and b is div by both 3 and 5 ")
elif (b%3==0 and b%5==0)and(c%3==0 and c%5==0):
    print("b and c is div by both 3 and 5")
elif(c%3==0 and c%5==0)and(a%3==0 and a%5==0):
    print("c and a variable is div by both 3 and 5")
else:
    print("no variable divisible by 3 and 5")