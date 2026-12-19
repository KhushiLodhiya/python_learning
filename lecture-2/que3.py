# Grade based on marks: m>=90 = A, 90>m>=80 = B, 80>m>=70 = C, 70>m = D

mark=int(input("Enter your marks: "))

if mark>=90 :
    print("A")
elif mark>=80 and mark<90 :
    print("B")
elif mark>=70 and mark<80 :
    print("C")
else :
    print("D")