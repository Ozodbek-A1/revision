class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(amount, "so'm qo'shildi")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(amount, "so'm yechildi")
        else:
            print("Hisobda yetarli mablag' mavjud emas")

    def show_balance(self):
        print("Owner:", self.owner)
        print("Balance:", self.__balance)


account1 = BankAccount("Aziz", 1000)

account1.show_balance()

account1.deposit(500)

account1.withdraw(300)

account1.show_balance()