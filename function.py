
#match case function

num=int(input("enter the values:"))
 
match num:
 case 1:
            print("day 1")
 case 2: 
            print("day 2")
 case 3:
            print("day 3")
 case 4:
            print("day 5")
 case _: 
            print("dafault condition")

#function calling 
def add():
       print("hello python")
add()

#function argument methods:
def add(a,b):
       c=a+b
       print(c)
add(5,10)

#no argument,no return
def greet():
       print("welcome python")
greet()

# with argument,no return
def sample(name):
       print("hello:",name)
sample("varshini")

#no argument,with return
def great():
       return"ukinfotech"
name =great()
print("hello:",name)

#with argument,with return
def get_name(a,b):
       return a+b
result=get_name(10,40)
print("addition:",result)

#default argument values

def myfunction (name="ukinfotech"):
       print("I WORKED IN"+name)
myfunction()
myfunction("varshini")
myfunction("annam")
myfunction()
myfunction("abi")