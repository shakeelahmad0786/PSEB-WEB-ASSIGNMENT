# 20.py - remove vs discard
cities = {"Lahore", "Multan", "Quetta"}
cities.remove("Multan")
cities.discard("Karachi")
print(len(cities))
print("Multan" in cities)
# remove("Karachi") KeyError (error) deta, kyunke Karachi set mein nahi hai.
# discard() mein item na ho to koi error nahi aata.