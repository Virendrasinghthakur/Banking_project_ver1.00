import json
import os
from database import Load, Save


class Customer:
    def __init__(self, db_file='customer.json'):
        self.db_file = db_file
        self.loader = Load()
        self.saver = Save()
        self.customers = self.load_data()

    def load_data(self):
        if os.path.exists(self.db_file):
            with open(self.db_file, 'r') as file:
                try:
                    return json.load(file)
                except json.JSONDecodeError:
                    return []
        return []

    def save_data(self):
        with open(self.db_file, 'w') as file:
            json.dump(self.customers, file, indent=4)

    def create_new_profile(self, name, adhar, pan, gender, phone_num):
        profile = {
            'name': name,
            'adhar': adhar,
            'pan': pan,
            'gender': gender,
            'phone_no': phone_num
        }
        
        self.customers.append(profile)
        self.save_data()
        return f'Account created successfully for {name}'

    def update_profile(self, adhar, field, new_value):
        for customer in self.customers:
            if customer['adhar'] == adhar:
                if field in customer:
                    customer[field] = new_value
                    self.save_data()
                    return "Profile updated successfully"
                else:
                    return 'Invalid field'
        return 'No account found with this Aadhaar number'

    def delete_profile(self, adhar):
        for customer in self.customers:
            if customer['adhar'] == adhar:
                self.customers.remove(customer)
                self.save_data()
                return 'Profile deleted successfully'
        return 'No account found with this Aadhaar number'

    def view_profile(self, adhar):
        for customer in self.customers:
            if adhar == customer['adhar']:
                return customer
        return 'No account found'

