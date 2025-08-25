import json
import os
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal
from database import Load, save
from fastapi import FastAPI
from datetime import date

app = FastAPI()

load_account_data = Load().load_account_data
save_account_data = save().save_account_data

class account_check(BaseModel):
    holder_name: Annotated[str, Field(..., description='name of the customer', examples=['Nitin'])]
    adhar: Annotated[int, Field(..., description='customer adhar number', examples=[123456789012])]
    birthdate: Annotated[int, Field(..., gt=0, lt=120, description='age between 1 to 120')]
    pan_no: Annotated[str, Field(..., description='customer pan number', examples=['ABCDE1234F'])]
    gender: Annotated[Literal['male','female','others'], Field(..., description='enter gender')]
    phone: Annotated[int, Field(..., description='customer phone number', examples=[9876543210])]
    email: Annotated[str, Field(..., description='customer email address', examples=['abc@gmail.com'])]
    account_type: Annotated[Literal['saving','current','salary','demat'], Field(..., description='type of account', examples=['savings'])]
    balance: Annotated[int, Field(..., gt=0, description='balance want to deposite', examples=[1000])]
    marital_status: Annotated[Literal['single','married','divorced','widowed'], Field(..., description='marital status', examples=['single'])]
    status: Annotated[Literal['active','inactive'], Field(..., description='status of account', examples=['active'])]

    @computed_field
    @property   
    def create_id(self) -> int:
        if not load_account_data:
            return 1
        previous_id = load_account_data['account_no']
        return previous_id + 1


# ✅ API endpoint fixed
@app.post('/create_account')
def create_account(acc_info: account_check):
    account_info = {
        'account_no': acc_info.create_id,
        'holder_name': acc_info.holder_name,
        'adhar': acc_info.adhar,
        'pan_no': acc_info.pan_no,
        'age': 20,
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

    # ⚡️ Fixed: removed self, using global list
    if not hasattr(create_account, "account_list"):
        create_account.account_list = []

    create_account.account_list.append(account_info)
    save_account_data(create_account.account_list)

    return {"message": f"✅ Account created successfully! Your Account No: {account_info['account_no']}"}
