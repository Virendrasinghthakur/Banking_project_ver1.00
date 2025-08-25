import json
import os
from database import Load, Save


class Auth:
    def __init__(self):
        self.loader = Load()
        self.saver = Save()
        self.data = self.loader.load_auth_data()

    def save_auth_data(self):
        self.saver.save_auth_data(self.data)

    def auth_user(self, user_name, password):
        """Return account_no if login is valid, else False"""
        for customer in self.data:
            if customer['user_id'] == user_name and customer['password'] == password:
                return customer['account_no']
        return False


class User:
    def __init__(self):
        self.loader = Load()
        self.saver = Save()
        self.auth_data = self.loader.load_auth_data()
        self.account_data = self.loader.load_account_data()
        self.auth = Auth()

    def save_auth_data(self):
        self.saver.save_auth_data(self.auth_data)

    def save_account_data(self):
        self.saver.save_account_data(self.account_data)

    def create_user(self, adhar, account_no, user_name, password):
        # Refresh data
        self.account_data = self.loader.load_account_data()
        self.auth_data = self.loader.load_auth_data()
        
        for customer in self.account_data:
            if customer['account_no'] == account_no and customer['adhar'] == adhar:
                # Check duplicate user_id
                for user in self.auth_data:
                    if user_name == user['user_id']:
                        return 'ID already in use, try another'

                users = {
                    "user_id": user_name,
                    "password": password,
                    "account_no": customer['account_no'],
                    "role": "customer"
                }
                self.auth_data.append(users)
                self.save_auth_data()
                return "User created successfully"

        return "Account not found with given Aadhaar!"

    def login_user(self, user_name, password):
        account_no = self.auth.auth_user(user_name, password)
        if not account_no:
            return 'Invalid credentials'

        # Refresh account data
        self.account_data = self.loader.load_account_data()
        for customer in self.account_data:
            if customer['account_no'] == account_no:
                return customer

        return 'Customer not found'

    def delete_user(self, user_name, password):
        account_no = self.auth.auth_user(user_name, password)
        if not account_no:
            return "Invalid credentials"

        # Refresh data
        self.account_data = self.loader.load_account_data()
        self.auth_data = self.loader.load_auth_data()

        # Remove from accounts
        self.account_data = [c for c in self.account_data if c['account_no'] != account_no]
        # Remove from authentication
        self.auth_data = [u for u in self.auth_data if u['user_id'] != user_name]

        self.save_auth_data()
        self.save_account_data()
        return "User deleted successfully"
