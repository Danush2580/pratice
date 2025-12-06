
from array import *
def triple(num):
    num_list=list(num)
    n=len(num_list)
    result=[]
    for i in range(n):
        for j in range(i+1,n):
            for k in range(j+1,n):
                if num_list[i]+num_list[j]+num_list[k]==0:
                    triplet=sorted(num_list), i,j,k
                    if triplet not in result:
                        result.append(triplet)
    return result
num=array("i",[-1,0,1,2,-1,-4])  
print(list(triple(num)))




def is_palindrome(s):
    return s == s[::-1]

def find_all_palindromes(text):
    n = len(text)
    palindromes = set()
    
    for i in range(n):
        for j in range(i + 1, n + 1):
            substr = text[i:j]
            if is_palindrome(substr) and len(substr) > 1:
                palindromes.add(substr)
    
    return palindromes


user_input = input("Enter a string to find all palindromic substrings: ")


palindromes = find_all_palindromes(user_input)

if palindromes:
    print("\nPalindromic substrings found:")
    for p in sorted(palindromes):
        print(p)
else:
    print("No palindromic substrings found.")

              
def count_distinct_palindromic_substrings(s):
    n = len(s)
    palindromes = []
    def expand_around_center(left, right):
        while left >= 0 and right < n and s[left] == s[right]:
            substring = s[left:right+1]
            if substring not in palindromes:
                palindromes.append(substring)
            left -= 1
            right += 1
    for i in range(n):
        expand_around_center(i, i)       
        expand_around_center(i, i + 1)  
    return len(palindromes), palindromes
s = input("Enter the string: ")
count, pal_list = count_distinct_palindromic_substrings(s)
print(f"\nTotal distinct palindromic substrings: {count}")
print("Palindromic substrings found:")
for p in sorted(pal_list):
    print(p)
