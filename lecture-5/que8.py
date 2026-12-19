# WAP to find factorial of first n number using for loop.

n=int(input("Enter number as n: "))
fact=1

for i in range(1,n+1) :
    fact=i*fact
print(fact)