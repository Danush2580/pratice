text=input("enter a string : ")
print(text[3:7:-3])
print(text[::-1])
print(text[5:3:-1])
if text[::-1]==text:
    print("\n The give String is also a Palindrome ")
else:
    print("\n The give String is not a Palindrome ")
    