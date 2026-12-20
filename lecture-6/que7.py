# Recursion
# WRF to print all element in list.

marks=[55,89,75,40,93]
cities=["rajkot","ahmedabad","mumbai","surat"]

def show(list,idx=0) :
    if idx==len(list) :
        return

    print(list[idx])
    show(list,idx+1)

show(marks)
show(cities)
