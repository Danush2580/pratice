

a=int(input("Enter a digit : "))
b=int(input("Enter a digit : "))
print("\n sum of A+B is : ",a+b)
print("\n Difference betweeb A and B is : ",a-b)
print("\n Multiplicant of A and B is : ",a*b)
print("\n Division of A by B is : ",a/b)
print("\n Modulus of A and B is : ",a%b)
print("\n Floor Division of A and B is : ",a//b)
print("\n Square of A is : ",a**2)
print("\n Cube of A is : ",a**3)
print("\n Square of B is : ",b**2)
print("\n Cube of B is :",b**3)
print("\n Sum of A square and B square is : ",a**2+b**2)
print("\n Difference between A square and B square is : ",a**2-b**2)
print("\n Sum of A cube and B cube is : ",a**3+b**3)
print("\n Difference between A cube and B cube is : ",a**3-b**3)


i=int(input("\n Enter how many tables you need : "))
i=i+1
print("\n Tables of A are ")

for num in range(1,i):
    print(f"\n Multiple of {a} and {num} is ", num*a)
    
print("\n Tables of B are ")

for num in range(1,i):
    print(f"\n Multiple of {b} and {num} is ", num*b) 

 
    
letter=input("\n Okay Lets Try String Slicing. if you want to try then type yes else type no : ")
if  letter=="yes"or letter=="y":
    text=input("\n Enter a string : ")
    print("\n Original String is : ",text)
    sl1=int(input("\n Enter the index number for slicing ex 2 from : "))
    sl2=int(input("\n Enter the index number for slicing ex 3 to : "))
    print("\n Sliced String is : ",text[sl1:sl2])
    sl3=int(input("\n If you need to slice a string reversed then types input as ex 2 from : "))
    sl4=int(input("Enter the index number for slicing ex -3 to : "))
    print("\n Sliced String is : ",text[sl3:sl4])
else:
    letter=="no"or"n"
    print("\n Okay see you Soon..!")
    
        
    
    
    
    