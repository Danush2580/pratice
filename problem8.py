user=input("Enter any INPUT: ")
if user.isdigit():
    print("You entered a number.")
    char=chr(int(user))
    print("The character for the ASCII value", user, "is", char)
else:
    print("You entered a string.")
    sp = [ord(char) for char in user]
    print("The ASCII values of the characters are:", sp)
    print("The sum of the ASCII values is:", sum(sp))