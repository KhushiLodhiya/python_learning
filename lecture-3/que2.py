# WAP to check if a list conatains a paliidrom of element.

marks=[11,22,22,11]

copy_marks = marks.copy()
copy_marks.reverse()

if marks==copy_marks :
    print("Pallidrom")
else :
    print("NOT Pallidrom")