# 28.py - Update an order
order = {"item": "Biryani", "plates": 2, "price": 700}
order["plates"] = 3
order["drink"] = "Lassi"
order.update({"price": 1050, "city": "Karachi"})
print(order)