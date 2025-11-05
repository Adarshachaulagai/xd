class bank ():
    def __init__(self, account_no,balance=100,):
        self.account_no = account_no
        self.balance = balance

    def deposit (self,amount):
        self.balance+=amount
    def withdraw (self, amount):
        if amount>self.balance:
            print('not enough balance!')
        else:
            self.balance-=amount
    def 
      