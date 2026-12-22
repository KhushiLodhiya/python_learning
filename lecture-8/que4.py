# WAF to find in which line of the file does the word "learning" occurs first.
#  print -1 if word not found.

def check_for_line() :
    word="learning"
    line_no=True

    with open("practice.txt","r") as f :
        data=True
        while data :
            data=f.readline()
            if(word in data) :
                print(line_no)
                return
            line_no+=1
        print(-1)
check_for_line()

