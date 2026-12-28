class BankAccount:
    def __init__(self, owner, account_number, _balance):
        if not isinstance(account_number, int) or isinstance(account_number, bool):
            raise TypeError('Account_number must be an integer')
        if not isinstance(_balance, (int, float)) or isinstance(_balance, bool):
            raise TypeError('Balance must be a number')
        if _balance < 0:
            raise ValueError('Balance cannot be negative')


        self.owner = owner
        self.account_number = account_number
        self._balance = _balance

    @staticmethod
    def _validate_amount(amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise TypeError('Amount must be a number')
        elif amount <= 0:
            raise ValueError('Amount must greater than 0')

    def deposit(self, amount):
        BankAccount._validate_amount(amount)
        self._balance += amount

    def withdraw(self, amount):
        BankAccount._validate_amount(amount)
        if amount > self._balance:
            raise ValueError('Amount cannot be greater than balance')
        self._balance -= amount

    def transfer(self, other_account, amount):
        BankAccount._validate_amount(amount)
        if self == other_account:
            raise ValueError("Cannot transfer self to itself")
        self.withdraw(amount)
        other_account.deposit(amount)

    def get_balance(self):
        return self._balance

    def __str__(self):
        return f'Owner: {self.owner}, balance: {self._balance}, account number: {self.account_number}'

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.account_number == other.account_number

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return self._balance < other.get_balance()


class SavingsAccount(BankAccount):
    def __init__(self, owner, account_number, _balance, _interest_rate):
        if _interest_rate <= 0:
            raise ValueError("Interest rate cannot be negative or equal to zero")
        super().__init__(owner, account_number, _balance)
        self._interest = _interest_rate / 100

    def add_interest(self):
        self._balance += self._balance * self._interest


class BusinessAccount(BankAccount):
    def __init__(self, owner, account_number, _balance, credit_limit):
        if not isinstance(credit_limit, (int, float)) or isinstance(_balance, bool):
            raise TypeError('Credit_limit must be a number')
        if credit_limit < 0:
            raise ValueError("Credit limit cannot be negative")
        super().__init__(owner, account_number, _balance)
        self.credit_limit = credit_limit

    def credit_limit_set(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise TypeError('Amount must be a number')
        elif amount < 0:
            raise ValueError('Amount cannot be negative')
        if self._balance >= 0:
            self.credit_limit = amount
        else:
            raise ValueError('Credit limit cannot be changed due to oustanding debts')

    def withdraw(self, amount):
        BankAccount._validate_amount(amount)
        if amount > self._balance + self.credit_limit:
            raise ValueError('Insufficient available funds')
        self._balance -= amount


def main():
    account1 = BankAccount("Oleh", 1, 1000)
    account2 = BankAccount("Denis", 2, 2000)
    account3 = SavingsAccount("Max", 3, 2000, 10)
    account4 = BusinessAccount("Anastasia", 4, 200, 2000)

    account1.deposit(100)
    print(account1.get_balance())
    account1.withdraw(200)
    print(account1.get_balance())
    account2.transfer(account1, 1000)
    print(account1.get_balance())
    print(account2.get_balance())

    account3.add_interest()
    print(account3.get_balance())

    print(account1)
    print(account2)
    print(account3)

    print(account1 < account2)
    print(account1 > account2)
    print(account1.__lt__(account2))

    account4.withdraw(300)
    print(account4.get_balance())

    # account4.credit_limit_set(100)


if __name__ == '__main__':
    main()


