def same_right_digit(a,b):
    return(a%10==b%10)
a=int(input("Enter a number : "))
b=int(input("Enter a number : "))
print("true" if same_right_digit(a,b) else "false")