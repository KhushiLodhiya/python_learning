# from file conataing numbers seprated by number. print count of even number.

count=0
with open("number.txt","r") as f :
    data = f.read()
    print(data)
    nums = data.split(",")
    for val in nums :
        if(int(val)%2==0) :
            count+=1
print(count)