x1=int(input("Enter the position of 1st kangaroo : "))
v1=int(input("Enter the position of 2nd kangaroo : "))
x2=int(input("Enter the speed of  first kangaroo : "))
v2=int(input("enter the speed of  second kangoroo : "))
jump=int(input("Enter the number of jumps : "))
result="NO"
for jump in range(1,jump+1):
    pos1=x1+v1*jump
    pos2=x2+v2*jump
    if pos1==pos2:
        result="YES"
        break
print(result)
