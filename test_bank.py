# test_bank.py
import unittest
from bank import BankAccount

class TestBankAccount(unittest.TestCase):

    def test_deposit(self):
        acc = BankAccount()
        acc.deposit(100)
        self.assertEqual(acc.balance, 100)

    def test_withdraw(self):
        acc = BankAccount(200)
        acc.withdraw(50)
        self.assertEqual(acc.balance, 150)

    def test_withdraw_insufficient(self):
        acc = BankAccount(30)
        result = acc.withdraw(50)
        self.assertEqual(result, "Insufficient funds")

if __name__ == "__main__":
    unittest.main()
