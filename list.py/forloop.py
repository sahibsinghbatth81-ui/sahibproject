# n=int(input(""))
# sum=0
# for i in range(1,n+1):
#     sum=sum+i
#     i=i+1
# print(sum)

# row=int(input(""))
# for i in range(1,row+1,2):
#     print("*"*i)
# for j in range(1,i):
#     print(" "*j)

# n=int(input(""))
# sum=0
# for i in range(2,n+1,2):
#      print(i)
#      sum=sum+i
# print(sum)

#scaline right triangle
# row=10
# for i in range(1,row+1,2):
#      print(" "*(row-i), end="" )
#      print("*"*i)

# rows =int(input("ENTER NO OF ROWS YOU WANT TO PRINT:"))

# for i in range(1, rows + 1,2):
#      print(" " * (rows - i), end="")
#      print("* " * i)

# n=int(input(""))
# for i in range(1,n+1):
#     if(i%2!=0):
#         continue
#     print(i)

#finding all perfect squares in a range
# n=int(input())
# end=int(input())
# for i in range(n,end+1):
#     for j in range(1,i+1):
#         if(j*j==i):
#             print(i,"is a perfect sqaure")
          

#find if given no is a perfect square
# n=int(input(""))
# for i in range(1,n+1):
#     if i*i==n:
#         print(n,"is the perfect square",i)
#         break
# else:
#     print(n,"is not a perfect square")

#perfect no
# n=int(input(""))
# sum=0
# for i in range(1,n):
#     sum=sum+i
#     if(n%i==0)and(sum==n):
#         print(n,"is a perfect no")
#         break
# else:
#     print(n,"is not a perfect no")

# num=int(input(""))
# rev=0
# while (num>0):
#     rem=num%10
#     rev=rev*10+rem
#     num=num//10
# if(rev==num):
#     print(rev,"is a palindrome")

# n=int(input(""))
# count=0
# for i in range(1,n+1):
#     if n%i==0:
#         count=count+1
# if count==2:
#     print("prime no")
# else:
#     print("not a prime no")

# s="programming"
# for i in s:
#     print(i,end=" ")

#string slicing
s="wallpaper"
