# 1 
# 2 3
# 4 5 6
# 7 8 9 10
a=int(input("enter the no : "))
b=1
for i in range(1,a+1):
    for j in range(i):
        print(b,end=" ")
        b+=1
    print()