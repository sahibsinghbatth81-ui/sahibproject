#Using "and" operator
user=input("Enter the user name")
password=input("Enter the password")

if(user=='admin'and password=='admin123'):
    print("Login succesful")
else:
    print("invalid credentials")

#Using "or" operator
marks=int(input("enter marks in lpu nest exam:"))
jee=int(input("enter percentile in jee:"))

if(120<=marks<=400 or 70<=jee<=100):
    print("Aligible for admission")
else:
    print("not aligible")
#using "not" operator
