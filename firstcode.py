count=0
n=0
t=['apple','mango','pineapple','mango','apple']
for i in range(len(t)):
    if t[n]==t[i]:
        i-=1
        count+=1
    n+=1
print(count)
    
# t=['apple','mango','pine','mango','apple']
# for i in range(len(t)):
#     print(t[0])