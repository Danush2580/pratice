

f=lambda x: [print(i) for i in range(1,x)]
f(6)



num=[1,2,3,4,5]
squares=map(lambda x : x+2,num)
print(list(squares))

f=list(map(lambda i : '*' * (i+1),range(5)))
for i in f:
    print(i)
    
n=5
_=list(map(lambda i : print(' '*(n-i)+'*' * (2*i+1)),range(5)))
print()


n=5
f=list(map(lambda i : print(' '  *i + "*" * (2*(n-i)-1)), range(n)))

n = 5
list(map(lambda i: print(' ' * (n - i - 1) + ''.join(str(j*2) for j in range( 1, 2 * i + 2))), range(n)))

n = 5
list(map(lambda i: print(' ' * (n - i - 1) + ''.join(str(j) for j in range(1, 2 * i +1))), range(n)))


list(map(lambda i: print(' ' * (n - i - 1) + ' '.join(str(j) for j in range(1,  i +1))), range(n)))



n=5
list(map(lambda i: print(" " * (n - i - 1) + " ".join(chr(65+j) for j in range(1*i+1))), range(n)))





n = 5
diamond = list(map(lambda i: " " * (n - i) + " ".join(str(j) for j in range(1, i + 1)), range(1, n + 1)))
diamond += list(map(lambda i: " " * (i + 1) + " ".join(str(j) for j in range(1, n - i)), range(n - 1)))
print("\n".join(diamond))

n=9
m2=list(map(lambda i: " "*(n-i)+" ".join(str(j)for j in range(1,i+1)),range(1,n+1)))
m2+=list(map(lambda i: " "*(i+1)+" ".join(str(j)for j in range(1,n-i)),range(n-1)))
print("\n".join(m2))
