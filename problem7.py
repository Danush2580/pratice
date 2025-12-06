list_1=[]
for i in range(0,4):
    a=int(input("Enter a number : "))
    list_1.append(a)
for j in list_1:
    if j%3==0 and j%5==0:
        print(j, "The number you entered are divisible by both 3 and 5")