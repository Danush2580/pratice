
num = abs(int(input("Enter a number : ")))
sum=0
for j in range (1,num):
    if num % j ==0:
        sum=sum+j
if sum==num:
    print(" perfect number")
else:
    print("it is not a perfect number")   




a=abs(int(input("Enter a number : ")))
sum=0
for i in range(1, a):
    if a % i ==0:
        sum=sum+i
if sum == a:
    print("perfect number")
else:
    print("not a perfect number")