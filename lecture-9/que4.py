# Complex number addtion
# operation overloading 

class Complex :

    def __init__(self, real, img) :
        self.img = img
        self.real = real
    
    def show_num(self) :
        print( self.real, "i +", self.img, "j" )
    
    def __add__(self,num2) :
        new_real = self.real + num2.real
        new_img = self.img + num2.img
        return Complex(new_real , new_img)

num1 = Complex(2,3)
num2 = Complex(4,5)
num1.show_num()
num2.show_num()

num3 = num1 + num2
num3.show_num()

#  Pyhton course complete