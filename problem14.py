text=input("enter a string : ")
result=""
for char in text:
    ascii_value=ord(char)
    if "A"<=char<="Z":
        new_char=chr(ascii_value + 32)
    else:
        new_char=chr(ascii_value - 32)
    result=result+new_char
print(text)
print(result)