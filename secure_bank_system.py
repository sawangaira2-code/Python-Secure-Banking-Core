import json
import datetime
import os

class SecureAccount:
    def __init__(self, owner, balance, account_no):
        #  Encapsulation: To Keep The Variables Private 
        self.__owner = owner
        self.__balance = balance
        self.__account_no = account_no
        self.__transaction_history = []
        self.__log_transaction(f"Account created for {owner}")

    def __log_transaction(self, message):
        """Internal method to record transactions with timestamps."""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.__transaction_history.append(f"[{timestamp}] {message}")

    def get_balance(self):
        """Official way to check balance."""
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive! ")
        
        self.__balance += amount
        self.__log_transaction(f"Deposited: Rs.{amount}")
        print(f" Success: Rs.{amount} credited. Current Balance: Rs.{self.get_balance()}")

    def withdraw(self, amount):
        if amount > self.__balance:
            print(f"❌ Transaction Failed: Insufficient funds for {self.__owner}.")
            return False
        if amount <= 0:
            print("❌ Transaction Failed: Invalid amount.")
            return False
        
        self.__balance -= amount
        self.__log_transaction(f"Withdrawn: Rs.{amount}")
        print(f" Success: Rs.{amount} debited. Remaining: Rs.{self.get_balance()}")
        return True

    def get_statement(self):
        """Prints a professional bank statement."""
        print(f"\n--- Bank Statement for {self.__owner} (Acc: {self.__account_no}) ---")
        for record in self.__transaction_history:
            print(record)
        print(f"Final Balance: Rs.{self.get_balance()}\n")

# --- Project Execution ---
if __name__ == "__main__":
    try:
        # Creating a professional instance
        user_acc = SecureAccount("Sawan", 50000, "UK12345")
        
        user_acc.deposit(15000)
        user_acc.withdraw(5000)
        user_acc.withdraw(70000)  #this will fail due to insufficient fund.

        # Printing the final statement
        user_acc.get_statement()
        
    except Exception as e:
        print(f"System Error: {e}")
