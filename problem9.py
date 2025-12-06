case=input("Enter a String : ")
count=0
for char in case:
    if char.isalpha():
        count += 1
        if char.islower():
            print(f"{char} is a lowercase letter.")
            print(count(), "lowercase letters found so far.")
        elif char.isupper():
            print(f"{char} is an uppercase letter.")
            print(count(), "uppercase letters found so far.")
    elif char.isdigit():
        count += 1
        print(f"{char} is a digit.")
        print(count(), "digits found so far.")
    elif char.isspace():
        print(f"{char} is a whitespace character.")
        print(count(), "whitespace characters found so far.")
    else:
        print(f"{char} is a special character.")    
        
    