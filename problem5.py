abin=input("enter a name or word : ")
count=0
for i in abin:
    if i=='a' or i=='A' or i=='e' or i=='E' or i=='i' or i=='I' or i=='o' or i=='O' or i=='u' or i=='U':
        print(i)
        count=count+1
print("Total number of vowels in the given word is : ",count)