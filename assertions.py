def withdraw(balance, amount):
    if amount > balance:
        return balance
    else:
        return balance - amount
