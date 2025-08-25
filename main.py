from fastapi import FastAPI, HTTPException
from transaction import Transaction
from authentication import User
from Account_manage import Account
from datetime import date
from data_validation import account_check
from database import Load, Save

# Initialize components
loader = Load()
saver = Save()
authentication = User()
transaction = Transaction()
account = Account()

app = FastAPI(title="Banking System API", version="1.0.0")


@app.get('/')
def home():
    return {"message": "Welcome to the Bank Management System API"}


def create_id():
    """Generate new account ID"""
    data = loader.load_account_data()
    if data and len(data) > 0:
        last_id = data[-1]['account_no']
        return last_id + 1
    else:
        return 1001


@app.post('/create_account')
def create_account_api(acc_info: account_check):
    try:
        result = account.create_account(acc_info)
        return {"message": result, "status": "success"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# Authentication Routes
@app.post('/authentication/create_user')
def create_user(adhar: int, account_no: int, user_name: str, password: str):
    result = authentication.create_user(adhar, account_no, user_name, password)
    return {"message": result}


@app.post('/authentication/login_user')
def login_user(user_name: str, password: str):
    result = authentication.login_user(user_name, password)
    return {"data": result}


@app.delete('/authentication/delete_user')
def delete_user(user_name: str, password: str):
    result = authentication.delete_user(user_name, password)
    return {"message": result}


# Transaction Routes
@app.post("/transaction/deposit")
def deposit(user_name: str, password: str, amount: int):
    result = transaction.deposit(user_name, password, amount)
    return {"message": result}


@app.post('/transaction/withdraw')
def withdraw(user_name: str, password: str, amount: int):
    result = transaction.withdraw(user_name, password, amount)
    return {"message": result}


@app.get('/transaction/check_balance')
def check_balance(user_name: str, password: str):
    result = transaction.check_balance(user_name, password)
    return {"balance": result}


@app.get('/transaction/show_history')
def show_history(user_name: str, password: str):
    result = transaction.show_history(user_name, password)
    return {"history": result}


@app.post('/transaction/transfer')
def transfer(user_name1: str, password1: str, user_name2: str, password2: str, amount: int):
    result = transaction.transfer(user_name1, password1, user_name2, password2, amount)
    return {"message": result}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)