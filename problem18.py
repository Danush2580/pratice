import bcrypt
x=input("Enter your name : ")
y=input("Enter your girl friend name : ")
z=input("Do you love her : ")
a=input("Symbol of your love : ")
c=x+z+a+y
pas=c.encode('utf-8')
salt=bcrypt.gensalt()
hashed=bcrypt.hashpw(pas,salt)
print(f"\n check for your Entered data :", "\n", c)
print(f"\n Here is your Highly Secured password : ",hashed[::-1])
