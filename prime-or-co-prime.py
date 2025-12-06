num=abs(int(input("Enter a number : ")))
num1=abs(int(input("Enter a number : ")))
a=[]
b=[]
for i in range(1,num+1):
    if num % i == 0:
        a.append(i)
for j in range(1,num1+1):
    if num1 % j == 0:
        b.append(j)
print("Factors of", num, "are:", a)
print("Factors of", num1, "are:", b)
if a == b:
    print("Both numbers have the same factors.")
else:
    print("Both numbers do not have the same factors.")
breaks = False
if len(a) == 2 and len(b) == 2:
    if a[0] == 1 and a[1] == num and b[0] == 1 and b[1] == num1:
        print("Both numbers are prime.")
        breaks = True
if not breaks:
    if len(a) == 1 or len(b) == 1:
        print("At least one number is not prime.")
    else:
        print("Both numbers are not prime.")
if len(a) == 2 and len(b) == 2: 
    if a[0] == 1 and a[1] == num and b[0] == 1 and b[1] == num1:
        print("Both numbers are co-prime.")
    else:
        print("Both numbers are not co-prime.")
else:
    print("At least one number is not co-prime.")
if len(a) == 1 or len(b) == 1:
    print("At least one number is not co-prime.")       



             
  