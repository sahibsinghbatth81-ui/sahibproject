# cgpas=[5,4.6,7.1,9.1,8.2]
# k=list(filter(lambda n:n>7,cgpas))
# print(k)

# food=['apple','orange','onion','oats','kiwi']
# o=list(filter(lambda n:n[0]=='o',food))
# print(o)

# def exam():
#     print("25 jan")
#     res()

# def res():
#     print('31 dec')

# def session():
#     print('13 jan')
#     exam()

# def final():
#     session()

# final()

# def add(n):
#     return n+10

# def sq(n):
#     return n*n

# def sub(n):
#     return n-5

# print(sub(add(sq(5))))

def fib(n):
    if n<=1:
        return 1
    else:
        return fib(n-1)+fib(n-2)

num=int(input())

for i in range(0,num+1):
    print(fib(i),end=" ")