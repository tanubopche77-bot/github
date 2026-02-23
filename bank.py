import json
import random
from pathlib import Path

class Bank:
    database = "data.json"
    data = []

    # Load data
    if Path(database).exists():
        with open(database, "r") as f:
            try:
                data = json.load(f)
            except:
                data = []
    else:
        with open(database, "w") as f:
            json.dump([], f)

    # Migrate old data
    for user in data:
        if "accountNo." in user:
            user["account_no"] = user.pop("accountNo.")
    with open(database, "w") as f:
        json.dump(data, f, indent=4)

    @classmethod
    def save_data(cls):
        with open(cls.database, "w") as f:
            json.dump(cls.data, f, indent=4)

    @classmethod
    def generate_account_number(cls):
        while True:
            acc = ''.join(random.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", k=8))
            if not any(user.get("account_no") == acc for user in cls.data):
                return acc

    @classmethod
    def create_account(cls, name, age, email, pin):
        if age < 18:
            return "Age must be 18+"
        if not pin.isdigit() or len(pin) != 4:
            return "PIN must be exactly 4 digits"

        account = {
            "name": name,
            "age": age,
            "email": email,
            "pin": pin,
            "account_no": cls.generate_account_number(),
            "balance": 0
        }
        cls.data.append(account)
        cls.save_data()
        return account

    @classmethod
    def find_user(cls, account_no, pin):
        for user in cls.data:
            if user.get("account_no") == account_no and user["pin"] == pin:
                return user
        return None

    @classmethod
    def deposit(cls, account_no, pin, amount):
        user = cls.find_user(account_no, pin)
        if not user:
            return "Invalid credentials"
        if amount <= 0 or amount > 10000:
            return "Deposit must be between 1 and 10000"
        user["balance"] += amount
        cls.save_data()
        return f"Deposited successfully. Balance: {user['balance']}"

    @classmethod
    def withdraw(cls, account_no, pin, amount):
        user = cls.find_user(account_no, pin)
        if not user:
            return "Invalid credentials"
        if amount <= 0:
            return "Invalid amount"
        if user["balance"] < amount:
            return "Insufficient balance"
        user["balance"] -= amount
        cls.save_data()
        return f"Withdraw successful. Balance: {user['balance']}"