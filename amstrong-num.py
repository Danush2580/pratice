a=int(input("Enter a number: "))
temp=a
sum=0
while a!=0:
    b=a%10
    b=b**3  
    sum=sum+b
    a=a//10
if temp==sum:
    print("Armstrong number")   
else:
    print("Not an Armstrong number")
    
    