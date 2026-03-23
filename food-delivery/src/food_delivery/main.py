from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import Session, select
from .model import Address, Customer, Restaurant, Category, Menu, Orders, Items, Delivery_Partners, Delivery, Payment, Rating, Review
from .database import get_session


app=FastAPI()


@app.post("/Address/")
def create_Address(address: Address, session: Session=Depends(get_session)):
  session.add(address)
  session.commit()
  session.refresh(address)
  return address

@app.get("/Address/")
def get_Address(session: Session=Depends(get_session)):
  address = session.exec(select(Address)).all()
  return address

@app.get("/Address/{address_id}")
def get_Address_by_id(address_id:int, session: Session=Depends(get_session)):
  address= session.get(Address, address_id)
  return address

@app.delete("/Address/{address_id}", status_code=204)
def delete_Address(address_id: int, session: Session=Depends(get_session)):
    address = session.get(Address, address_id)
    if not address:
        raise HTTPException(status_code=404, detail="Address not found")
    session.delete(address)
    session.commit()
    return {"detail": f"Address {address_id} deleted"}

@app.delete("/Address", status_code=204)
def delete_all_Address(session: Session=Depends(get_session)):
    address = session.exec(select(Address)).all()
    for address in address:
        session.delete(address)
    session.commit()
    return {"detail": "All Address deleted"}

@app.post("/Customer/")
def create_Customer(customer: Customer, session: Session=Depends(get_session)):
  session.add(customer)
  session.commit()
  session.refresh(customer)
  return customer

@app.get("/Customer/")
def get_Customer(session: Session=Depends(get_session)):
  customer = session.exec(select(Customer)).all()
  return customer

@app.get("/Customer/{customer_id}")
def get_Customer_by_id(customer_id:int, session: Session=Depends(get_session)):
  customer= session.get(Customer, customer_id)
  return customer

@app.delete("/Customer/{customer_id}", status_code=204)
def delete_Customer(customer_id: int, session: Session=Depends(get_session)):
    customer = session.get(Customer, customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    session.delete(customer)
    session.commit()
    return {"detail": f"Customer {customer_id} deleted"}

# Delete all Customer
@app.delete("/Customer", status_code=204)
def delete_all_Customer(session: Session=Depends(get_session)):
    customer = session.exec(select(Customer)).all()
    for customer in customer:
        session.delete(customer)
    session.commit()
    return {"detail": "All Customer deleted"}

@app.post("/Restaurant/")
def create_Restaurant(restaurant: Restaurant, session: Session=Depends(get_session)):
  session.add(restaurant)
  session.commit()
  session.refresh(restaurant)
  return restaurant

@app.get("/Restaurant/")
def get_Restaurant(session: Session=Depends(get_session)):
  restaurant = session.exec(select(Restaurant)).all()
  return restaurant

@app.get("/Restaurant/{restaurant_id}")
def get_Restaurant_by_id(restaurant_id:int, session: Session=Depends(get_session)):
  restaurant= session.get(Restaurant, restaurant_id)
  return restaurant

@app.delete("/Restaurant/{restaurant_id}", status_code=204)
def delete_Restaurant(restaurant_id: int, session: Session=Depends(get_session)):
    restaurant = session.get(Restaurant, restaurant_id)
    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")
    session.delete(restaurant)
    session.commit()
    return {"detail": f"Restaurant {restaurant_id} deleted"}

# Delete all Restaurant
@app.delete("/Restaurant", status_code=204)
def delete_all_Restaurant(session: Session=Depends(get_session)):
    restaurant = session.exec(select(Restaurant)).all()
    for restaurant in restaurant:
        session.delete(restaurant)
    session.commit()
    return {"detail": "All Restaurant deleted"}

@app.post("/Category/")
def create_Category(category: Category, session: Session=Depends(get_session)):
  session.add(category)
  session.commit()
  session.refresh(category)
  return category

@app.get("/Category/")
def get_Category(session: Session=Depends(get_session)):
  category = session.exec(select(Category)).all()
  return category

@app.get("/Category/{category_id}")
def get_Category_by_id(category_id:int, session: Session=Depends(get_session)):
  category= session.get(Category, category_id)
  return category

@app.delete("/Category/{category_id}", status_code=204)
def delete_Category(category_id: int, session: Session=Depends(get_session)):
    category = session.get(Category, category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    session.delete(category)
    session.commit()
    return {"detail": f"Category {category_id} deleted"}

# Delete all Category
@app.delete("/Category", status_code=204)
def delete_all_Category(session: Session=Depends(get_session)):
    category = session.exec(select(Category)).all()
    for category in category:
        session.delete(category)
    session.commit()
    return {"detail": "All Category deleted"}

@app.post("/Menu/")
def create_Menu_Items(menu: Menu, session: Session=Depends(get_session)):
  session.add(menu)
  session.commit()
  session.refresh(menu)
  return menu

@app.get("/Menu/")
def get_Menu(session: Session=Depends(get_session)):
  menu = session.exec(select(Menu)).all()
  return menu

@app.get("/Menu/{menu_id}")
def get_Menu_by_id(menu_id:int, session: Session=Depends(get_session)):
  menu= session.get(Menu, menu_id)
  return menu

@app.delete("/Menu/{menu_id}", status_code=204)
def delete_Menu(menu_id: int, session: Session=Depends(get_session)):
    menu = session.get(Menu, menu_id)
    if not menu:
        raise HTTPException(status_code=404, detail="Menu not found")
    session.delete(menu)
    session.commit()
    return {"detail": f"Menu {menu_id} deleted"}

# Delete all Menu
@app.delete("/Menu", status_code=204)
def delete_all_Menu(session: Session=Depends(get_session)):
    menu = session.exec(select(Menu)).all()
    for menu in menu:
        session.delete(menu)
    session.commit()
    return {"detail": "All Menu deleted"}

@app.post("/Orders/")
def create_Orders(orders: Orders, session: Session=Depends(get_session)):
  session.add(orders)
  session.commit()
  session.refresh(orders)
  return orders

@app.get("/Orders/")
def get_Orders(session: Session=Depends(get_session)):
  orders = session.exec(select(Orders)).all()
  return orders

@app.get("/Orders/{orders_id}")
def get_Orders_by_id(orders_id:int, session: Session=Depends(get_session)):
  orders= session.get(Orders, orders_id)
  return orders

@app.delete("/Orders/{orders_id}", status_code=204)
def delete_Orders(orders_id: int, session: Session=Depends(get_session)):
    orders = session.get(Orders, orders_id)
    if not orders:
        raise HTTPException(status_code=404, detail="Orders not found")
    session.delete(orders)
    session.commit()
    return {"detail": f"Orders {orders_id} deleted"}

# Delete all Orders
@app.delete("/Orders", status_code=204)
def delete_all_Orders(session: Session=Depends(get_session)):
    orders = session.exec(select(Orders)).all()
    for orders in orders:
        session.delete(orders)
    session.commit()
    return {"detail": "All Orders deleted"}

@app.post("/Items/")
def create_Items(items: Items, session: Session=Depends(get_session)):
  session.add(items)
  session.commit()
  session.refresh(items)
  return items

@app.get("/Items/")
def get_Items(session: Session=Depends(get_session)):
  items = session.exec(select(Items)).all()
  return items

@app.get("/Items/{items_id}")
def get_Items_by_id(items_id:int, session: Session=Depends(get_session)):
  items= session.get(Items, items_id)
  return items

@app.delete("/Items/{items_id}", status_code=204)
def delete_Items(items_id: int, session: Session=Depends(get_session)):
    items = session.get(Items, items_id)
    if not items:
        raise HTTPException(status_code=404, detail="Items not found")
    session.delete(items)
    session.commit()
    return {"detail": f"Items {items_id} deleted"}

# Delete all Items
@app.delete("/Items", status_code=204)
def delete_all_Items(session: Session=Depends(get_session)):
    items = session.exec(select(Items)).all()
    for items in items:
        session.delete(items)
    session.commit()
    return {"detail": "All Items deleted"}

@app.post("/Delivery_Partners/")
def create_Delivery_Partners(partners: Delivery_Partners, session: Session=Depends(get_session)):
  session.add(partners)
  session.commit()
  session.refresh(partners)
  return partners

@app.get("/Delivery_Partners/")
def get_Delivery_Partners(session: Session=Depends(get_session)):
  partners = session.exec(select(Delivery_Partners)).all()
  return partners

@app.get("/Delivery_Partners/{partners_id}")
def get_Delivery_Partners_by_id(partners_id:int, session: Session=Depends(get_session)):
  partners= session.get(Delivery_Partners, partners_id)
  return partners

@app.delete("/Delivery_Partners/{partners_id}", status_code=204)
def delete_Delivery_Partners(partners_id: int, session: Session=Depends(get_session)):
    partners = session.get(Delivery_Partners, partners_id)
    if not partners:
        raise HTTPException(status_code=404, detail="Delivery_Partners not found")
    session.delete(partners)
    session.commit()
    return {"detail": f"Delivery_Partners {partners_id} deleted"}

# Delete all Delivery_Partners
@app.delete("/Delivery_Partners", status_code=204)
def delete_all_Delivery_Partners(session: Session=Depends(get_session)):
    partners = session.exec(select(Delivery_Partners)).all()
    for partners in partners:
        session.delete(partners)
    session.commit()
    return {"detail": "All Delivery_Partners deleted"}

@app.post("/Delivery/")
def create_Delivery(delivery: Delivery, session: Session=Depends(get_session)):
  session.add(delivery)
  session.commit()
  session.refresh(delivery)
  return delivery

@app.get("/Delivery/")
def get_Delivery(session: Session=Depends(get_session)):
  delivery = session.exec(select(Delivery)).all()
  return delivery

@app.get("/Delivery/{delivery_id}")
def get_Delivery_by_id(delivery_id:int, session: Session=Depends(get_session)):
  delivery= session.get(Delivery, delivery_id)
  return delivery

@app.delete("/Delivery/{delivery_id}", status_code=204)
def delete_Delivery(delivery_id: int, session: Session=Depends(get_session)):
    delivery = session.get(Delivery, delivery_id)
    if not delivery:
        raise HTTPException(status_code=404, detail="Delivery not found")
    session.delete(delivery)
    session.commit()
    return {"detail": f"Delivery {delivery_id} deleted"}

# Delete all Delivery
@app.delete("/Delivery", status_code=204)
def delete_all_Delivery(session: Session=Depends(get_session)):
    delivery = session.exec(select(Delivery)).all()
    for delivery in delivery:
        session.delete(delivery)
    session.commit()
    return {"detail": "All Delivery deleted"}

@app.post("/Payment/")
def create_Payment(payment: Payment, session: Session=Depends(get_session)):
  session.add(payment)
  session.commit()
  session.refresh(payment)
  return payment

@app.get("/Payment/")
def get_Payment(session: Session=Depends(get_session)):
  payment = session.exec(select(Payment)).all()
  return payment

@app.get("/Payment/{payment_id}")
def get_Payment_by_id(payment_id:int, session: Session=Depends(get_session)):
  payment= session.get(Payment, payment_id)
  return payment

@app.delete("/Payment/{payment_id}", status_code=204)
def delete_Payment(payment_id: int, session: Session=Depends(get_session)):
    payment = session.get(Payment, payment_id)
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    session.delete(payment)
    session.commit()
    return {"detail": f"Payment {payment_id} deleted"}

# Delete all Payment
@app.delete("/Payment", status_code=204)
def delete_all_Payment(session: Session=Depends(get_session)):
    payment = session.exec(select(Payment)).all()
    for payment in payment:
        session.delete(payment)
    session.commit()
    return {"detail": "All Payment deleted"}

@app.post("/Rating/")
def create_Rating(rating: Rating, session: Session=Depends(get_session)):
  session.add(rating)
  session.commit()
  session.refresh(rating)
  return rating

@app.get("/Rating/")
def get_Rating(session: Session=Depends(get_session)):
  rating = session.exec(select(Rating)).all()
  return rating

@app.get("/Rating/{rating_id}")
def get_Rating_by_id(rating_id:int, session: Session=Depends(get_session)):
  rating= session.get(Rating, rating_id)
  return rating

@app.delete("/Rating/{rating_id}", status_code=204)
def delete_Rating(rating_id: int, session: Session=Depends(get_session)):
    rating = session.get(Rating, rating_id)
    if not rating:
        raise HTTPException(status_code=404, detail="Rating not found")
    session.delete(rating)
    session.commit()
    return {"detail": f"Rating {rating_id} deleted"}

# Delete all Rating
@app.delete("/Rating", status_code=204)
def delete_all_Rating(session: Session=Depends(get_session)):
    rating = session.exec(select(Rating)).all()
    for rating in rating:
        session.delete(rating)
    session.commit()
    return {"detail": "All Rating deleted"}


@app.post("/Review/")
def create_Review(review: Review, session: Session=Depends(get_session)):
  session.add(review)
  session.commit()
  session.refresh(review)
  return review

@app.get("/Review/")
def get_Review(session: Session=Depends(get_session)):
  review = session.exec(select(Review)).all()
  return review

@app.get("/Review/{review_id}")
def get_Review_by_id(review_id:int, session: Session=Depends(get_session)):
  review= session.get(Review, review_id)
  return review

@app.delete("/Review/{review_id}", status_code=204)
def delete_Review(review_id: int, session: Session=Depends(get_session)):
    review = session.get(Review, review_id)
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    session.delete(review)
    session.commit()
    return {"detail": f"Review {review_id} deleted"}

# Delete all Review
@app.delete("/Review", status_code=204)
def delete_all_Review(session: Session=Depends(get_session)):
    review = session.exec(select(Review)).all()
    for review in review:
        session.delete(review)
    session.commit()
    return {"detail": "All Review deleted"}
