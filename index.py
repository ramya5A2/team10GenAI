# mall_coupon_system.py

import uuid
import random
from datetime import datetime

# -----------------------------
# Customer Data
# -----------------------------

class Customer:
    def __init__(self, customer_id, name):
        self.customer_id = customer_id
        self.name = name
        self.purchase_history = []

    def add_purchase(self, store, category, amount):
        purchase = {
            "store": store,
            "category": category,
            "amount": amount,
            "time": datetime.now()
        }
        self.purchase_history.append(purchase)

    def total_spent(self):
        return sum(p["amount"] for p in self.purchase_history)

    def favorite_category(self):
        categories = {}
        for p in self.purchase_history:
            categories[p["category"]] = categories.get(p["category"], 0) + 1
        if categories:
            return max(categories, key=categories.get)
        return None


# -----------------------------
# Coupon System
# -----------------------------

class Coupon:
    def __init__(self, category, discount):
        self.coupon_id = str(uuid.uuid4())[:8]
        self.category = category
        self.discount = discount
        self.issued_at = datetime.now()

    def display(self):
        return f"Coupon {self.coupon_id}: {self.discount}% off on {self.category}"


class CouponEngine:

    CATEGORY_COUPONS = {
        "Fashion": [10, 15, 20],
        "Electronics": [5, 10],
        "Food": [10, 20],
        "Beauty": [15, 25]
    }

    def generate_coupon(self, customer: Customer):

        favorite = customer.favorite_category()

        if favorite is None:
            favorite = random.choice(list(self.CATEGORY_COUPONS.keys()))

        discount = random.choice(self.CATEGORY_COUPONS[favorite])

        return Coupon(favorite, discount)


# -----------------------------
# Mall System
# -----------------------------

class MallCouponSystem:

    def __init__(self):
        self.customers = {}
        self.engine = CouponEngine()

    def register_customer(self, name):
        customer_id = str(uuid.uuid4())[:6]
        customer = Customer(customer_id, name)
        self.customers[customer_id] = customer
        print(f"Customer Registered: {name} (ID: {customer_id})")
        return customer

    def record_purchase(self, customer_id, store, category, amount):
        customer = self.customers.get(customer_id)

        if not customer:
            print("Customer not found")
            return

        customer.add_purchase(store, category, amount)

        print(f"Purchase Recorded: {store} - ₹{amount}")

        # Real-time coupon decision
        if amount > 1000:
            coupon = self.engine.generate_coupon(customer)
            print("🎉 Real-time Coupon Issued!")
            print(coupon.display())

    def show_customer_summary(self, customer_id):
        customer = self.customers.get(customer_id)

        if not customer:
            print("Customer not found")
            return

        print("\nCustomer Summary")
        print("-------------------")
        print("Name:", customer.name)
        print("Total Spent:", customer.total_spent())
        print("Favorite Category:", customer.favorite_category())


# -----------------------------
# Simulation
# -----------------------------

def main():

    mall = MallCouponSystem()

    # Register Customer
    customer = mall.register_customer("Rahul")

    # Simulated Purchases
    mall.record_purchase(customer.customer_id, "Zudio", "Fashion", 1200)
    mall.record_purchase(customer.customer_id, "Reliance Digital", "Electronics", 2500)
    mall.record_purchase(customer.customer_id, "Food Court", "Food", 400)

    # Summary
    mall.show_customer_summary(customer.customer_id)


if __name__ == "__main__":
    main()