class BankAccount:
    def __init__(self, owner: str, balance: float):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount: float):
        if amount <= 0:
            return 'Deposit must be more than 0'
        self.__balance += amount
        return f"Deposited {amount}"

    def withdraw(self, amount: float):
        if amount > self.__balance:
            return 'Not enough balance'
        self.__balance -= amount
        return f"Withdrew {amount}"

    def get_balance(self):
        return self.__balance

    def __str__(self):
        return f"BankAccount(owner={self.owner}, balance={self.__balance})"

account = BankAccount(owner='Vishad', balance=1000)

print(account)
print(account.deposit(amount=500))
print(account.withdraw(amount=2000))
print(account.withdraw(amount=300))
print(account.get_balance())

try:
    print(account.__balance)
except AttributeError:
    print('Cannot access __balance directly')