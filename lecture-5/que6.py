# FOR LOOP
# search for a number X in this tuple using loop.
# [1,4,9,16,25,36,49,64,81,100]

value=(1,4,9,16,25,36,49,64,81,100)
x=100
i=0
for el in value :
    if(el==x) :
        print(x, "found at index", i)
    i+=1