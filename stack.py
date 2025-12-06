stack=[]
stack.append('chennai')
stack.append('Mumbai')
stack.append('Delhi')
print('Initial Stack:',stack)

stack.pop()
stack.pop()
stack1=stack


print("stack after poping",stack)






from collections import deque

stack = deque()
stack.append('chennai')
stack.append('Mumbai')
stack.append('delhi')
stack.append('Thiruvananthapuram')
stack.append('Trichy')
stack.append('Pune')

print('Initial stack:')
print(stack)
print('\nElements popped from stack:')
print(stack.pop())
print(stack.pop())
print(stack.pop())

print('\nStack after elements are popped:')
print(stack)


def array1():
    stack=[]
    stack.append("h")