#object oriented programming language
class sample:
      a=int(input("enter the a values:"))
      print(a)
      def add(self):
            print("hello world")
obj=sample()
obj.add()

#inheritance
class father():
      f_name="a"
      f_age=25
class daugther(father):
      d_name="b"
      d_age=12
obj=daugther()
print("father name is:",obj.f_name)
print("daugther name is:",obj.d_name)

#type single
class addition():
      def add (self):
            a=int(input("enter the a values:"))
            b=int(input("enter the b values:"))
            c=a+b
            print(c)
class subtraction():
      def sub(self):
            a=int(input("enter the a values:"))
            b=int(input("enter the b values:"))
            c=a-b
            print(c)
obj=subtraction()
obj.add()
obj.sub()

#multiple
class addition():
      def add (self):
            a=int(input("enter the a values:"))
            b=int(input("enter the b values:"))
            c=a+b
            print(c)
class subtraction():
      def sub(self):
            a=int(input("enter the a values:"))
            b=int(input("enter the b values:"))
            c=a-b
            print(c)
class sample(addition,subtraction):
       def base (self):
              self.add
              self.sub
obj=sample()
obj.base()

#multilevel
class addition():
      def add (self):
            a=int(input("enter the a values:"))
            b=int(input("enter the b values:"))
            c=a+b
            print(c)
class subtraction(addition):
      def sub(self):
            a=int(input("enter the a values:"))
            b=int(input("enter the b values:"))
            c=a-b
            print(c)
class sample (subtraction):
       def base (self):
              self.add()
              self.sub()
obj=sample()
obj.base()

#polymorphism
class tomato():
       def type(self):
              print("vegetable")
       def color(self):
              print("red")
class apple():
         def type(self):
              print("fruit")
         def color(self):
              print("red")
def func(self):
                self.type()
                self.color()
obj_tomato=tomato()
obj_apple=apple()
func(obj_tomato)
func(obj_apple)

#method over riting

class grandfather():
        def display(self):
                print("i am grandfather:")
class father(grandfather):
        def display(self):
                print("i am father:")
class son (father):
        def display(self):
                print("i am son")
obj=son()
obj.display()