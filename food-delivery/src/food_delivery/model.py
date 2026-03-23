from pydantic import BaseModel
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime, time
from decimal import Decimal

class Address(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  city: str | None=Field(default=None)
  state: str | None=Field(default=None)
  country: str | None=Field(default=None)
  pincode: int | None=Field(default=None)
  latitude: float | None=Field(default=None)
  longitude: float | None=Field(default=None)


class Customer(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name: str | None=Field(default=None)
  phone:  str | None=Field(default=None)
  email: str = Field(index=True, unique=True)
  address_id: int | None=Field(default=None, foreign_key="address.id")
  address: Address | None= Relationship()


class Restaurant(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name: str | None=Field(default=None)
  phone:  str | None=Field(default=None)
  email: str = Field(index=True, unique=True)
  address_id: int | None=Field(default=None, foreign_key="address.id")
  address: Address | None= Relationship()
  opening_time: time | None=Field(default=None)
  closing_time: time | None=Field(default=None)
  status: str | None=Field(default=None)


class Category(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name: str | None=Field(default=None)


class Menu(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  restaurant_id: int | None=Field(default=None, foreign_key="restaurant.id")
  restaurant: Restaurant | None= Relationship()
  name: str | None=Field(default=None)
  category_id: int | None=Field(default=None, foreign_key="category.id")
  category: Category | None= Relationship()
  price: Decimal | None=Field(default=None)


class Orders(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  customer_id: int | None=Field(default=None, foreign_key="customer.id")
  customer: Customer | None= Relationship()
  restaurant_id: int | None=Field(default=None, foreign_key="restaurant.id")
  restaurant: Restaurant | None= Relationship()
  address_id: int | None=Field(default=None, foreign_key="address.id")
  address: Address | None= Relationship()
  order_date: datetime | None=Field(default=None)
  amount: Decimal | None=Field(default=None)
  status: str | None=Field(default=None)


class Items(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  order_id: int | None=Field(default=None, foreign_key="orders.id")
  order:  Orders | None= Relationship()
  quantity: int | None=Field(default=None)
  price: Decimal | None=Field(default=None)
  status: str | None=Field(default=None)


class Delivery_Partners(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  name: str | None=Field(default=None)
  phone:  str | None=Field(default=None)
  vehicle_type: str | None=Field(default=None)
  vehicle_number: str | None=Field(default=None)
  status: str | None=Field(default=None)


class Delivery(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  order_id: int | None=Field(default=None, foreign_key="orders.id")
  order:  Orders | None= Relationship()
  partner_id: int | None=Field(default=None, foreign_key="delivery_partners.id")
  partner: Delivery_Partners | None= Relationship()
  delivery_time: datetime | None=Field(default=None)
  status: str | None=Field(default=None)


class Payment(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  order_id: int | None=Field(default=None, foreign_key="orders.id")
  order:  Orders | None= Relationship()
  refrence_id: int | None=Field(default=None)
  amount: Decimal | None=Field(default=None)
  method: str | None=Field(default=None)
  date: datetime | None=Field(default=None)
  status: str | None=Field(default=None)


class Rating(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  customer_id: int | None=Field(default=None, foreign_key="customer.id")
  customer: Customer | None= Relationship()
  restaurant_id: int | None=Field(default=None, foreign_key="restaurant.id")
  restaurant: Restaurant | None= Relationship()
  rating: int | None=Field(default=None)
  date: datetime | None=Field(default=None)


class Review(SQLModel, table=True):
  id: int | None=Field(default=None, primary_key=True)
  customer_id: int | None=Field(default=None, foreign_key="customer.id")
  customer: Customer | None= Relationship()
  restaurant_id: int | None=Field(default=None, foreign_key="restaurant.id")
  restaurant: Restaurant | None= Relationship()
  review: str | None=Field(default=None)
  date: datetime | None=Field(default=None)