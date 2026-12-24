# Object oriented programming
# Define a circle class to create circle with radius r using constructer.
# Define Area() method of the class which calculate the area of circle.
# Define parameter() method of the class  which allows you to calculate the perimeter of the circle.

class Circle :
    
    def __init__(self,radius) :
        self.radius=radius

    def cal_area(self) :
        area = 3.14 * (self.radius ** 2)
        print(area)

    def cal_perimeter(self) :
        perimeter = 2 * 3.14* self.radius
        print(perimeter)

c1=Circle(5)

c1.cal_area()
c1.cal_perimeter()
