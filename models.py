from pydantic import BaseModel

class Flight(BaseModel):
    name: str
    price: int

class Hotel(BaseModel):
    name: str
    price_per_night: int