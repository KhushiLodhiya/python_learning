# WAP to find greatest of 3 number entered by user.

a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
c=int(input("Enter third number: "))

if a>=b and a>=c :
    print("A is greater")
elif b>=a and b>=c :
    print("B is greater")
else :
    print("C is greater")