# Goal:
# Make Bank Account Class
# Deposit and Withdraw Method
# Check Balance
# Error Handling


class BankAccount:
    def __init__(self, account_no: str) -> None:
        self.account_no = account_no
        self.__balance: int = 0

    def get_balance(self):
        print(f"Account NO: {self.account_no}")
        print(f"Current Balance: {self.__balance}")

    def set_balance(self, balance: int) -> int:
        self.__balance = balance
        return self.__balance

    def deposit(self, add_balance: int) -> int:
        if add_balance > 0:
            self.__balance += add_balance
            print(f"Account NO: {self.account_no}")
            print(f"{add_balance} Amount Deposited")
        else:
            print("Deposit Amount Should Be Positive Value!")
        return self.__balance

    def withdraw(self, minus_balance: int) -> int:
        if minus_balance <= self.__balance:
            self.__balance -= minus_balance
            print(f"Account NO: {self.account_no}")
            print(f"{minus_balance} Amount Withdraw")
        else:
            print("Insufficient Balance")
        return self.__balance


if __name__ == "__main__":

    acc = BankAccount("456")
    acc.set_balance(5000)
    acc.get_balance()
    acc.deposit(10)
    acc.get_balance()
    acc.withdraw(30)
    acc.get_balance()

    print(acc)
    print([acc])

    acc2 = BankAccount("569")
    acc2.set_balance(500)
    acc2.get_balance()
    acc2.deposit(150)
    acc2.get_balance()
    acc2.withdraw(330)
    acc2.get_balance()

    print(acc2)
    print([acc2])
