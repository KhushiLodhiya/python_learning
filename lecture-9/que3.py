# Object oriented programming
# Create a class called Order which stores item & it's price.
# Use dunder function __gt__() to covey that :
# order1 > order2 if price of order1 > price of order 2.

class Order :
    
    def __init__(self, item, price) :
        self.item = item
        self.price = price
    
    def __gt__(self, order2) :
        return self.price > order2.price

order1 = Order("phone_cover" , 400)
order2 = Order("smart_card" , 1000)

print(order1 >  order2)

