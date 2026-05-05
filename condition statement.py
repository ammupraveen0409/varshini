#condition statement

#if-else statement
a=35
if a>20:
      print("greater")
else:
      print("invaild")

#if-elif-else

mark=int(input("enter the mark values:"))
if mark>85:
      print("a is a grade")
elif mark>65:
      print("b is a grade")
elif mark>45:
      print("c is a grade")
elif mark>20 and mark>10:
      print("just pass")
else:
      print("fail")

#nested if statement

username=input("enter the username:")
password=input("enter the password:")
if username=="annapoorani":
      if password=="annam123":
            print("login sucessfull")
      else:
            print("invaild password")
else:
      print("invaild username")
