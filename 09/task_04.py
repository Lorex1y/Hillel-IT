
from decimal import Decimal, InvalidOperation

EURO_BANKNOTES = list(map(Decimal, [5, 10, 20, 50, 100, 200, 500]))
EURO_COINS = list(map(Decimal, ['0.01', '0.02', '0.05', '0.10', '0.20', '0.50', '1', '2']))

def get_euro_amount() -> Decimal:
    """Get a euro from a user"""
    user_input = input("Enter a euro amount: ")

    try:
        amount = Decimal(user_input.replace(",", "."))

        if amount < 0:
            print("Value must be greater or equal zero")
            return get_euro_amount()

        return amount
    except InvalidOperation:
        print("Please enter a valid euro amount.")
        return get_euro_amount()


def calculate_minimum_currency_units(euro_amount: Decimal) -> tuple[dict, dict, int, int]:
    """Calculate the minimum number of banknotes and coins for a given amount of euro"""
    all_banknotes = {}
    all_coins = {}
    all_banknotes_count = 0
    all_coins_count = 0

    current_amount = euro_amount

    for unit in reversed(EURO_BANKNOTES):
        one_unit_count = 0
        while unit <= current_amount:
            one_unit_count += 1
            all_banknotes_count += 1
            all_banknotes[unit] = one_unit_count
            current_amount = current_amount - unit


    for unit in reversed(EURO_COINS):
        one_unit_count = 0
        while unit <= current_amount:
            one_unit_count += 1
            all_coins_count += 1
            all_coins[unit] = one_unit_count
            current_amount = current_amount - unit


    return all_banknotes, all_coins, all_banknotes_count, all_coins_count


def display_result(banknotes: dict, coins: dict, banknotes_count: int, coins_count: int) -> None:
    print("Banknotes:")
    for key, value in banknotes.items():
        print(f"{key} x {value}")

    print("Coins:")
    for key, value in coins.items():
        print(f"{key} x {value}")

    print(f"Banknotes count: {banknotes_count} ")
    print(f"Coins count: {coins_count} ")


def main():
    euro_amount = get_euro_amount()
    banknotes, coins, banknotes_count, coins_count = calculate_minimum_currency_units(euro_amount)
    display_result(banknotes, coins, banknotes_count, coins_count)



if __name__ == '__main__':
    main()