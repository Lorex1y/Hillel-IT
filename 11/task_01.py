class BankAccount:
    def __init__(self, owner, account_number, balance):
        if not isinstance(account_number, int) or isinstance(account_number, bool):
            raise TypeError("Account_number must be an integer")
        if account_number < 0:
            raise ValueError('Account_number cannot be negative')
        if not isinstance(balance, (int, float)) or isinstance(balance, bool):
            raise TypeError('Balance must be a number')
        if balance < 0:
            raise ValueError('Balance cannot be negative')


        self.owner = owner
        self.account_number = account_number
        self.__balance = balance

    def __str__(self):
        return f'Owner: {self.owner}, balance: {self.balance}, account number: {self.account_number}'

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.account_number == other.account_number

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance < other.balance

    @property
    def balance(self):
        return self.__balance

    @staticmethod
    def _validate_amount(amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise TypeError('Amount must be a number')

        if amount <= 0:
            raise ValueError('Amount must be positive')

    def _change_balance(self, amount):

        self.__balance += amount

    def deposit(self, amount):
        BankAccount._validate_amount(amount)
        self.__balance += amount

    def withdraw(self, amount):
        BankAccount._validate_amount(amount)
        if amount > self.balance:
            raise ValueError('Insufficient funds')
        self.__balance -= amount

    def transfer(self, other_account, amount):
        BankAccount._validate_amount(amount)

        if not isinstance(other_account, BankAccount):
            raise TypeError('Recipient must be a BankAccount')

        if self == other_account:
            raise ValueError('Cannot transfer to the same account')

        self.withdraw(amount)
        other_account.deposit(amount)

    def get_balance(self):
        return self.__balance




class SavingsAccount(BankAccount):
    def __init__(self, owner, account_number, balance, _interest_rate):
        if not isinstance(_interest_rate, (int, float)) or isinstance(_interest_rate, bool):
            raise TypeError('Interest rate must be a number')
        if not 0 < _interest_rate <= 100:
            raise ValueError('Interest rate must be between 0 and 100')

        super().__init__(owner, account_number, balance)
        self._interest = _interest_rate / 100

    def add_interest(self):
        self.deposit(self.balance * self._interest)


class BusinessAccount(BankAccount):
    def __init__(self, owner, account_number, balance, credit_limit):
        if not isinstance(credit_limit, (int, float)) or isinstance(credit_limit, bool):
            raise TypeError('Credit limit must be a number')

        if credit_limit < 0:
            raise ValueError('Credit limit cannot be negative')
        super().__init__(owner, account_number, balance)
        self.credit_limit = credit_limit

    def credit_limit_set(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise TypeError('Amount must be a number')

        if amount < 0:
            raise ValueError('Amount cannot be negative')
        if self.balance < 0:
            raise ValueError('Credit limit cannot be changed due to outstanding debts')

        self.credit_limit = amount


    def withdraw(self, amount):
        BankAccount._validate_amount(amount)
        if amount > self.balance + self.credit_limit:
            raise ValueError('Insufficient available funds')

        self._change_balance(-amount)


def main():
    account1 = BankAccount("Oleh", 1, 1000)
    account2 = BankAccount("Ivan", 2, 1000)
    account3 = SavingsAccount("Eldar", 3, 1000, 10)
    account4 = BusinessAccount("Maksym", 4, 1000, 10000)


    account1.deposit(1000)
    print(f"Account 1: {account1.get_balance()}")
    account2.withdraw(1000)
    print(f"Account 2: {account2.get_balance()}")
    account1.transfer(account2, 1000)
    print(f"Account 2: {account2.get_balance()}")
    account3.add_interest()
    print(f"Account 3: {account3.get_balance()}")
    account4.withdraw(2000)
    print(f"Account 4: {account4.get_balance()}")
    print(account1 == account2)
    print(account1 < account3)
    print(account1)
    print(account2)
    print(account3)
    print(account4)

    print("\n--- Restricted actions ---")
    try:
        account1.withdraw(100000)
    except (ValueError, TypeError) as error:
        print(f"Error: {error}")

    try:
        account1.transfer(account1, 100)
    except (ValueError, TypeError) as error:
        print(f"Error: {error}")

    try:
        account1.deposit(-500)
    except (ValueError, TypeError) as error:
        print(f"Error: {error}")

    try:
        account1.withdraw(-100)
    except (ValueError, TypeError) as error:
        print(f"Error: {error}")

    account4.withdraw(5000)
    print(f"Business balance: {account4.balance}")

    try:
        account4.withdraw(100000)
    except ValueError as error:
        print(f"Error: {error}")

    try:
        account1.balance = 999999
    except AttributeError as error:
        print(f"Error: {error}")



if __name__ == '__main__':
    main()


