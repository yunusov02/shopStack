from decimal import Decimal
import uuid

from pydantic import BaseModel

class ProductBaseSchema(BaseModel):
    name: str
    price: Decimal



class ProductReadSchema(BaseModel):
    id: uuid.UUID
    name: str
    price: Decimal


class ProductCreateSchema(BaseModel):
    name: str
    price: Decimal


class ProductUpdateSchema(BaseModel):
    name: str
    price: Decimal



