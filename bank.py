class BankAccount:
    def __init__(self, b=0):
        self.__balance=b
    def balance(self):
        return self.__balance
    def deposit(self,a):
        self.__balance+=a
    def withdraw(self,a):
        self.__balance-=a
    def __str__(self):
        return f"${self.__balance}"
a=BankAccount(1000)
a.deposit(500)
a.withdraw(100)
print(a.balance())