a=int(input("Enter a number: "))
if a<2 or a==0 or a==1:
    print("prime")
else:
    a=abs(a)
    count=0
    for i in range(2,a):
        if a%i==0:
            count+=1
    if count==0:
        print("prime")
    else:
        print("not prime")