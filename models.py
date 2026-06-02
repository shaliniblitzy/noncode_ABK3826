from dataclasses import dataclass, field
from typing import Optional
from datetime import date

@dataclass
class User:
    id: int
    name: str
    email: str
    age: int
    city: str
    country: str
    score: float
    created_at: date

    @classmethod
    def from_csv_row(cls, row: dict) -> 'User':
        return cls(id=int(row['id']), name=row['name'], email=row['email'],
                   age=int(row['age']), city=row['city'], country=row['country'],
                   score=float(row['score']),
                   created_at=date.fromisoformat(row['created_at']))

@dataclass
class Product:
    id: int
    sku: str
    name: str
    category: str
    price: float
    stock: int
    warehouse: str

@dataclass
class Order:
    id: int
    user_id: int
    product_id: int
    quantity: int
    total: float
    status: str
    shipped_at: Optional[date] = None
