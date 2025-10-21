# Project: Bank Account Class (Deposit & Withdraw)
# Day: 22 - Python Mini Projects Series
# Week 4: OOP & Little Challenges
# Author: Faiz Ur Rehman Ashrafi
# Goal:
#   - Create Bank Account Class
#   - Implement Deposit and Withdraw Methods
#   - Check Balance with Error Handling


class BankAccount:
    """A simple Bank Account class to demonstrate OOP concepts."""

    def __init__(self, account_no: str) -> None:
        """Initialize the account with a unique account number and zero balance."""
        self.account_no = account_no
        self.__balance: int = 0  # Private variable for encapsulation

    def get_balance(self):
        """Display the current balance."""
        print(f"\nAccount No: {self.account_no}")
        print(f"Current Balance: Rs.{self.__balance}")

    def set_balance(self, balance: int):
        """Set initial balance (for demo purpose)."""
        if balance >= 0:
            self.__balance = balance
        else:
            print("Balance cannot be negative!")

    def deposit(self, add_balance: int):
        """Deposit a positive amount into the account."""
        if isinstance(add_balance, (int, float)) and add_balance > 0:
            self.__balance += add_balance
            print(
                f"\nRs.{add_balance} deposited successfully in Account {self.account_no}"
            )
        else:
            print("Deposit amount should be a positive number!")

    def withdraw(self, minus_balance: int):
        """Withdraw amount if balance is sufficient."""
        if not isinstance(minus_balance, (int, float)) or minus_balance <= 0:
            print("Withdrawal amount must be a positive number!")
        elif minus_balance > self.__balance:
            print(f"Insufficient Balance in Account {self.account_no}")
        else:
            self.__balance -= minus_balance
            print(
                f"\nRs.{minus_balance} withdrawn successfully from Account {self.account_no}"
            )

    # Developer-friendly representation
    def __repr__(self) -> str:
        return f"BankAccount(account_no='{self.account_no}', balance={self.__balance})"

    # User-friendly representation for print()
    def __str__(self) -> str:
        return (
            f"\nAccount Summary\n"
            f"---------------------\n"
            f"Account Number : {self.account_no}\n"
            f"Current Balance: Rs.{self.__balance}\n"
        )


# -------------------------------
# Example Execution
# -------------------------------
if __name__ == "__main__":
    # First Account Example
    acc1 = BankAccount("456")
    acc1.set_balance(5000)
    acc1.get_balance()
    acc1.deposit(10)
    acc1.withdraw(30)
    acc1.get_balance()

    # Shows both __str__ and __repr__
    print(acc1)  # User-friendly
    print([acc1])  # Developer-friendly

    # Second Account Example
    acc2 = BankAccount("569")
    acc2.set_balance(500)
    acc2.get_balance()
    acc2.deposit(150)
    acc2.withdraw(330)
    acc2.get_balance()

    # Shows both __str__ and __repr__
    print(acc2)
    print([acc2])
