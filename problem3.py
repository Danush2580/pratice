num = input("Enter a number: ")
count3 = 0
count5 = 0
for i in num:
    if i == '3':
        count3 += 1
    if i == '5':
        count5 = count5+1
if count3 > count5:
    print("True")
else:
    print("False")
    

