# banking system
class bankAcc():
    def __init__(self, acc_no, name, balance=0):
        self.acc_no = acc_no
        self.name = name 
        self.balance = balance
    
    def withdrawl (self, amount):
        if amount> self.balance:
            print('insufficent Balance')
        else:
            self.balance -=amount
    def deposit (self,amount):
        self.balance +=amount

class savingAcc(bankAcc):
    def __init__(self, acc_no, name, balance=0, extra_charge=5):
        super().__init__(acc_no, name, balance)
        self.extra_charge = extra_charge
    def withdrawl(self, amount):
        if amount+self.extra_charge > self.balance:
            print('not sufficent Balance')
        else:
            self.balance -=amount
            self.balance -=self.extra_charge

acc1 = savingAcc('123a','ram',200, 7)
acc2 = savingAcc('b321','shyam')
print(acc1.balance)
print(acc2.balance)

class fixedAcc(bankAcc):
    def __init__(self, acc_no, name, balance=0, int_amt=0):
        super().__init__(acc_no, name, balance)
        self.int_amt=int_amt


    def withdrawl(self, amount):
        if amount > self.balance:
            print('not sufficent Balance')
        else:
            self.balance-=amount
            self.balance+=self.int_amt
            return super().withdrawl(amount)
    



        
