# Object oriented programming
# Create amount class with 2 attributes balance & acc no.
# Create method for credit, debit & pricing the balance

class Amount :

    def __init__(self, acc_no, balance) :
        self.acc_no=acc_no
        self.balance=balance

    def credit(self,amount) :
        self.balance -= amount
        print("Rs.", amount , "was credited")

    def debit(self) :
        self.balance += amount
        print("Rs.", amount , "was debited")

    def get_balance(self) :
        print("Your current balance is", self.balance)

a1=Amount(999999999999999,36500)
a1.credit(33500)
a1.get_balance()


    
