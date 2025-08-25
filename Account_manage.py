from datetime import date
import json
import os
from database import Load, Save
from authentication import Auth
from data_validation import account_check


class Account:
    def __init__(self):
        self.loader = Load()
        self.saver = Save()
        self.account = self.loader.load_account_data()

    def create_account(self, acc_info: account_check):
        account_info = {
            'account_no': acc_info.create_id,
            'holder_name': acc_info.holder_name,
            'adhar': acc_info.adhar,
            'pan_no': acc_info.pan_no,
            'age': acc_info.calculate_age,
            'DOB': acc_info.birthdate,
            'gender': acc_info.gender,
            'phone': acc_info.phone,
            'email': acc_info.email,
            'account_type': acc_info.account_type,
            'balance': acc_info.balance,
            'marital_status': acc_info.marital_status,
            'status': acc_info.status,
            'date_of_opening': str(date.today())
        }

        self.account.append(account_info)
        self.saver.save_account_data(self.account)
        return f"✅ Account created successfully! Your Account No: {acc_info.create_id}"

    def check_balance(self, account_no):
        for customer in self.account:
            if customer['account_no'] == account_no:
                return f"💰 Your account balance is: {customer['balance']}"
        return "❌ No such account found."

    def delete_account(self, user_name, password):
        auth = Auth()
        account_id = auth.auth_user(user_name, password)
        
        if not account_id:
            return "❌ Invalid credentials"
            
        for customer in self.account:
            if customer['account_no'] == account_id:
                self.account.remove(customer)
                self.saver.save_account_data(self.account)
                return "🗑️ Account deleted successfully."
        
        return "❌ No such account found."

