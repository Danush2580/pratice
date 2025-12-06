num=input("Enter a number: ")
sum=0
prime_digits = []
for digit in num:
    if digit in '2357':
        prime_digits.append(digit)
        sum=+int(prime_digits) 
print("Sum of prime digits:", sum)
        
