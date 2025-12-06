def even_or_odd():
    num = int(input("\n Enter a number: "))
    if num % 2 == 0:
        print("\nThe number is even.")
    else:
        print("\nThe number is odd.")
        


def square_list():
    list1=[]
    list2=[]
    n=int(input("\n Enter the no. of. elements:"))
    for i in range(n):
        num=int(input("\n Enter the number:"))
        list1.append(num)
        list2.append(num**2)
        print(list1)
        print(list2)
             


def start_pramid():
    n=input("\n enter the symbol : ")
    l=int(input("\n Enter the number of lines : " ))
    for i in range(1,l+1):
        print(i*n)
        



def display():
    list1=[
        ("Narendra Modi", "Gujarat"),
        ("Amit Shah", "Gujarat"),
        ("Rahul Gandhi", "Uttar Pradesh/Kerala"),
        ("Sonia Gandhi", "Uttar Pradesh"),
        ("Arvind Kejriwal", "Delhi"),
        ("Mamata Banerjee", "West Bengal"),
        ("Yogi Adityanath", "Uttar Pradesh"),
        ("Sharad Pawar", "Maharashtra"),
        ("Nitin Gadkari", "Maharashtra"),
        ("Pinarayi Vijayan", "Kerala")
    ]
    print("\n THE INDIAN POLITICIANS WITH THEIR RESPECTIVE STATES ARE:\n")
    indian_politician=map(str,list1)
    for j in indian_politician:
        print("\n",j)

def display1():
    list1=["Cillian Murphy (Tommy Shelby)",
        "Paul Anderson (Arthur Shelby)",
        "Helen McCrory (Polly Gray)",
        "Sophie Rundle (Ada Shelby)",
        "Finn Cole (Michael Gray)",
        "Joe Cole (John Shelby)"]
    peaky_blinders=list(map(str,list1))
    print(" \n Peaky Blinders Cast \n" )
    for i in peaky_blinders:
        print("\n",i)
        
def read_tup():
    pro1=[]
    pro2=input('\n enter the list of elements seperated by space : ')
    pro=[int(x) for x in pro2.split()]
    pro1.append(pro)
    n=len(pro)
    for i in range (n):
        for j in range(0,n):
            if pro[i]<pro[j]:
                temp=pro[j]
                pro[j]=pro[i]
                pro[i]=temp
    print("The sorted list is:",pro)           
                
                
            
            
even_or_odd()
square_list()
start_pramid()
display()
display1()
read_tup()

                


            
        

    



        

