pro=[]
n=int(input("Enter a number : "))
for count in range(0, n):
    user=int(input("Enter the elements: "))
    pro.append(user)
    root_square=int(user**0.5)
    if root_square*root_square==user:
        print(user, "is a perfect square")
    else:
        print(user, "is not a perfect square")
