# Object oriented programming
# Create student class that takes name & marks of 3 subject as argument in consturctor.
# then create method to print avg.

class Student :

    def __init__(self,name,marks) :
        self.name=name
        self.marks=marks

    def cal_avg(self) :
        sum=0
        for val in self.marks :
            sum+=val
        print("Hello ",self.name,"your average marks is ", sum/3)

s1=Student("Khushi",[80,70,60])
s1.cal_avg()