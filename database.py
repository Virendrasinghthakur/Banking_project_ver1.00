import json
import os


class Load:
    def load_account_data(self):
        if os.path.exists('account.json'):
            with open('account.json', "r") as f:
                try:
                    return json.load(f)
                except json.JSONDecodeError:
                    return []
        return []

    def load_trans_data(self):
        if os.path.exists('transaction.json'):
            with open('transaction.json', 'r') as trans_file:
                try:
                    return json.load(trans_file)
                except json.JSONDecodeError:
                    return []
        return []
    
    def load_auth_data(self):
        if os.path.exists('authentication.json'):
            with open('authentication.json', 'r') as auth_file:
                try:
                    return json.load(auth_file)
                except json.JSONDecodeError:
                    return []
        return []


class Save:
    def __init__(self):
        pass

    def save_account_data(self, data):
        with open('account.json', 'w') as df:
            json.dump(data, df, indent=4)

    def save_trans_data(self, data):
        with open('transaction.json', 'w') as trans_file:
            json.dump(data, trans_file, indent=4)
    
    def save_auth_data(self, data):
        with open('authentication.json', 'w') as auth_file:
            json.dump(data, auth_file, indent=4)