class BankAccount:
    def __init__(self,balance):
        self.__balance=balance
    def deposit(self,amount):
        self.__balance+=amount
    def withdraw(self,amount):
        if amount > self.__balance:
            print("your balance is low")
        else:
            self.__balance-=amount
            print(f"you withdraw {amount} from your account your balance is {self.__balance}")
    def get_balance(self):
        return self.__balance
bank=BankAccount(1000)
bank1=BankAccount(2000)
(bank.deposit(100))
(bank.withdraw(100))
print(bank1.get_balance())