num=int(input("enter number"))
#Prime number if it is div by 1 and itself

flag=True

for i in range(2,num//2):
    if num %i==0:
        flag=False
        break


if flag==True:
    print(num," prime number")
else:
    print(num, " is not prime number")