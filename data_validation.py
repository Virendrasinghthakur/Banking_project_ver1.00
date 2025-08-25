from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal
from datetime import date


class account_check(BaseModel):
    holder_name: Annotated[str, Field(..., description='name of the customer', examples=['Nitin'])]
    adhar: Annotated[int, Field(..., description='customer adhar number', examples=[123456789012])]
    birthdate: Annotated[str, Field(..., description='date of birth in YYYY-MM-DD format', examples=['1990-01-01'])]
    pan_no: Annotated[str, Field(..., description='customer pan number', examples=['ABCDE1234F'])]
    gender: Annotated[Literal['male','female','others'], Field(..., description='enter gender')]
    phone: Annotated[int, Field(..., description='customer phone number', examples=[9876543210])]
    email: Annotated[str, Field(..., description='customer email address', examples=['abc@gmail.com'])]
    account_type: Annotated[Literal['saving','current','salary','demat'], Field(..., description='type of account', examples=['saving'])]
    balance: Annotated[int, Field(..., gt=0, description='balance want to deposit', examples=[1000])]
    marital_status: Annotated[Literal['single','married','divorced','widowed'], Field(..., description='marital status', examples=['single'])]
    status: Annotated[Literal['active','inactive'], Field(..., description='status of account', examples=['active'])]

    @computed_field
    @property
    def create_id(self) -> int:
        from database import Load
        loader = Load()
        data = loader.load_account_data()
        if not data:
            return 1001
        return data[-1]['account_no'] + 1

    @computed_field
    @property
    def calculate_age(self) -> int:
        try:
            birth_year, birth_month, birth_day = map(int, self.birthdate.split('-'))
            today = date.today()
            age = today.year - birth_year
            if (today.month, today.day) < (birth_month, birth_day):
                age -= 1
            return age
        except:
            return 0