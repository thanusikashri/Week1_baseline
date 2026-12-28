"""Exercise 2: choose a delivery fee using a condition.

Ask for a delivery distance in kilometers. Print a fee of 0 when
the distance is 5 km or less; otherwise print a fee of 4.5.

Hint: distance can be a float. Store the fee in a variable before printing it.
"""

distance_km = float(input("Enter delivery distance in kilometers: "))

if distance_km <= 5:
	delivery_fee = 0.0
else:
	delivery_fee = 4.5

print("Delivery fee:", delivery_fee)