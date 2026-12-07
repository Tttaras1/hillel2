import re
import json


data = """
Order #10001
Customer: John Smith
Email: john@gmail.com
Phone: +380501234567
Product: Laptop
Price: 35000 UAH
Discount: 10%
Order #10002
Customer: Mike Johnson
Email: mike@example.com
Phone: 0671234567
Product: Smartphone
Price: 18000 UAH
Discount: 5%
Order #10003
Customer: Alice Brown
Email: alice@gmail.com
Phone: 0509876543
Product: Monitor
Price: 12000 UAH
Discount: 15%
"""


def parse_order_data(data: str) -> list[dict]:

    orders = [
        order for order in re.split(r"(?=Order #)", data) if order.split()
    ]

    return [
        {
            "order_id": int(re.search(r"Order #(\d+)", order).group(1)),
            "customer": re.search(r"Customer: (.*)", order).group(1),
            "email": re.search(r"Email: (.*)", order).group(1),
            "phone": re.search(r"Phone: (.*)", order).group(1),
            "product": re.search(r"Product: (.*)", order).group(1),
            "price": int(re.search(r"Price: (\d+)", order).group(1)),
            "discount": int(re.search(r"Discount: (\d+)%", order).group(1))
        } for order in orders
    ]


orders = parse_order_data(data)

total_orders = len(orders)
most_expensive_order = max(orders, key=lambda order: order["price"])
average_price = sum(order["price"] for order in orders) / total_orders
total_discount = sum(
    order["price"] * order["discount"] / 100
    for order in orders
)
gmail_customers = [
    order["customer"]
    for order in orders
    if order["email"].endswith("@gmail.com")
]

result = {
    "orders": orders,
    "statistics": {
        "total_orders": total_orders,
        "most_expensive_order": most_expensive_order,
        "average_price": round(average_price, 2),
        "total_discount": total_discount,
        "gmail_customers": gmail_customers
    }
}

with open("orders.json", "w", encoding="utf-8") as file:
    json.dump(result, file, indent=4, ensure_ascii=False)


print("Total orders:", total_orders)
print("Most expensive:", most_expensive_order)
print("Average price:", round(average_price, 2))
print("Total discount:", total_discount)
print("Gmail customers:", gmail_customers)
print("Export completed!")