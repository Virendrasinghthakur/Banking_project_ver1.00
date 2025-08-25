import json
import os
import datetime
from authentication import Auth
from database import Load, Save


class Transaction:
    def __init__(self):
        self.loader = Load()
        self.saver = Save()
        self.auth = Auth()
        self.transaction = self.loader.load_trans_data()
        self.account = self.loader.load_account_data()

    def refresh_data(self):
        """Refresh data from files"""
        self.transaction = self.loader.load_trans_data()
        self.account = self.loader.load_account_data()

    def generate_trans_id(self):
        if not self.transaction:
            return 1
        last = max([t['transaction_id'] for t in self.transaction], default=0)
        return last + 1

    def save_transaction(self, account_id, trans_type, amount):
        transaction_id = self.generate_trans_id()
        trans = {
            "transaction_id": transaction_id,
            "id": account_id,
            "type": trans_type,
            "amount": amount,
            "time": str(datetime.datetime.now())
        }
        self.transaction.append(trans)
        self.saver.save_trans_data(self.transaction)

    def deposit(self, user_name, password, amount):
        self.refresh_data()
        account_id = self.auth.auth_user(user_name, password)
        
        if not account_id:
            return 'Invalid credentials'
            
        for acc in self.account:
            if account_id == acc['account_no']:
                acc['balance'] += amount
                self.saver.save_account_data(self.account)
                self.save_transaction(account_id, "deposit", amount)
                return 'Deposit successful'
        return 'No account found'

    def withdraw(self, user_name, password, amount):
        self.refresh_data()
        account_id = self.auth.auth_user(user_name, password)
        
        if not account_id:
            return 'Invalid credentials'
            
        for acc in self.account:
            if account_id == acc['account_no']:
                if acc['balance'] < amount:
                    return 'Low balance'
                acc['balance'] -= amount
                self.saver.save_account_data(self.account)
                self.save_transaction(account_id, "withdraw", amount)
                return 'Withdrawal successful'
        return 'No account found'

    def check_balance(self, user_name, password):
        self.refresh_data()
        account_id = self.auth.auth_user(user_name, password)
        
        if not account_id:
            return 'Invalid credentials'
            
        for acc in self.account:
            if account_id == acc['account_no']:
                return acc['balance']
        return 'No account found'

    def show_history(self, user_name, password):
        self.refresh_data()
        account_id = self.auth.auth_user(user_name, password)
        
        if not account_id:
            return 'Invalid credentials'
            
        history = [trans for trans in self.transaction if trans['id'] == account_id]
        if history:
            return history
        return "No transaction history for this account"

    def transfer(self, user_name1, password1, user_name2, password2, amount):
        self.refresh_data()
        id1 = self.auth.auth_user(user_name1, password1)
        id2 = self.auth.auth_user(user_name2, password2)

        if not id1 or not id2:
            return "Invalid credentials"

        sender = None
        receiver = None
        for acc in self.account:
            if acc['account_no'] == id1:
                sender = acc
            if acc['account_no'] == id2:
                receiver = acc

        if not sender or not receiver:
            return "Invalid account(s)"

        if sender['balance'] < amount:
            return "Insufficient balance"

        # Perform transfer
        sender['balance'] -= amount
        receiver['balance'] += amount
        self.saver.save_account_data(self.account)

        self.save_transaction(id1, "transfer_out", amount)
        self.save_transaction(id2, "transfer_in", amount)

        return "Transfer successful"

