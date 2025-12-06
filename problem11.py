n=int(input("Enter a number : "))
num=n+1
root_cube=int(num)**(1/3)
if root_cube*root_cube*root_cube==num:
    print("YES")
else:
    print("NO")