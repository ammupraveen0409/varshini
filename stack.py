#stack
stack=[]
def push():
    element=input("enter the values:")
    stack.append(element)
    print(stack)
def pop():
    if not stack:
        print("stack is empty")
    else:
        e=stack.pop()
        print("removed values:",e)
def peek():
    if not stack:
        print("stack is empty")
    else:
        print(stack)
while True:
    print('enter your choice 1.add,2.remove,3.view,4.exit')
    choice=int(input("enter your choice:"))

    if choice==1:
        push()
    elif choice==2:
        pop()
        
    elif choice==3:
        peek()
    elif choice==4:
        break
    else:
        print("not invalide choice")

# hierchical inheritance
class dad:
    def property (self):
        print("dad property ")
class son (dad):
    def car (salf):
        print("son is car")
class son1(dad):
    def bike(self):
        print("son1,is bike")
obj=son1()
obj.bike()
obj.property()

#hybrid 
class grandfa:
    def property(a):
        print("grandfa property")
class dad(grandfa):
    def phone(a):
        print("dad phone")
class mom():
    def laptop(a):
        print("mom laptop")
class son1(mom,dad,grandfa):
    def bike(a):
        print("son1 is bike")
obj=son1()
obj.bike()
obj.laptop()
obj.phone()

#super()key
class parent:
    def __init__(self):
      print("parent construcator")
    def bike(self):
        print("son bike")
class child(parent):
    def __init__(self):
        super().__init__()
        super().bike()
        print("child class")
obj=child()


#def argument
def greet(name="guest"):
    print(name)
greet("varshini")

#args
def sum_number(*args1):
    result=sum(args1)
    return result
print(sum_number(1,2,3,4,5))

#kwargs
def key_values(**kwargs):
    for key,values in kwargs.items():
        print(key,values)
key_values(name="varshini",age=21,dept="MBA")

#recursion

def factorial(A):
    if A==1:
        return 3
    else:
        return A*factorial(A-1)
print(factorial(5))