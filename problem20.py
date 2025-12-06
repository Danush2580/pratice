
from array import*
value=array
x=[array("i",[2,4,6]),array("i",[1,3,5]),array("i",[8,1,7])]
y=[array("i",[3,4,5]),array("i",[7,9,8]),array("i",[2,3,4])]
z=[array("i",[0,0,0]),array("i",[0,0,0]),array("i",[0,0,0])]
for i in range (3):
    for j in range (3):
        sum=0
        for k in range(3):
            sum+=x[i][k]*y[k][j]
            z[j][j]=sum
print("\n Given Matrix 1 : ")
for d in x:
    print(list(d))
print("\n Given Matrix 2 : ")
for d in y: 
    print(list(d))

print("\n After matrix MUltiplication : ")
for l in z:
    print(list(l))
    

print("\n [+] Matrix Multiplication is done using array module in python")



from array import *

def transpose_array():
    x=[array("i",[1,2,4]),array("i",[5,6,9]),array("i",[2,4,5])]
    transpose=[]

    m=len(x[0])
    n=len(x)
    print("\n Original Matrix is : ")   
    for e in x:
  
        print(list(e))
    for j in range (m):
        new_array=array("i")
        for i in range(n):
            new_array.append(x[i][j])
        transpose.append(new_array)      
    print("\n Transposed Matrix is : ")
    for r in transpose:
        print(list(r))
    print("\n [+] Matrix Transpose is done using array module in python")
        
transpose_array()



from array import *
def matrix_binary_search():
    array1=array("i")
    for i in range(1,200):
        if i%2==0:
            array1.append(i)
    find=int(input("Enter the number to be searched: "))
    low = 0
    high=len(array1)-1
    found=False
    while low<=high:
        mid=(low+high)//2
        if array1[mid]==find:
                print("The number is found : ",mid)
                found=True
                break
        elif array1[mid]<find:
            
            low =mid+1
        else:
            high=mid-1
    if not found:
        print("The number is not found ")
    
    
    
matrix_binary_search()






from array import *

def check():
    x1=array('i')
    for j in range(1,90):
        if j%2==0:
            x1.append(j)  
    print(list(x1))
check()

        
                
        
    