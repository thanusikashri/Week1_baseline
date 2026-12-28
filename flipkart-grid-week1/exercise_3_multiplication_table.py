"""Exercise 3: print a multiplication table.

Ask for a whole number and print its products from 1 times that number
through 10 times that number.

Hint: use a for loop that visits the multipliers 1 through 10.
"""

number = int(input("Enter a whole number: "))

for multiplier in range(1, 11):
	print(f"{number} x {multiplier} = {number * multiplier}")