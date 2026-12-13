
import unittest
from account import Account


class TestAccount(unittest.TestCase):

    def setUp(self):
        self.account = Account("101", "Rahul", 5000)

    def test_deposit(self):
        self.account.deposit(1000)
        self.assertEqual(self.account.get_balance(), 6000)

    def test_withdraw(self):
        self.account.withdraw(1000)
        self.assertEqual(self.account.get_balance(), 4000)

    def test_insufficient_balance(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(10000)

    def test_negative_deposit(self):
        with self.assertRaises(ValueError):
            self.account.deposit(-500)


if __name__ == "__main__":
    unittest.main()
