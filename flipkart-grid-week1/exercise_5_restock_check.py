"""Exercise 5: flag low product stock.

For each stock level in [2, 8, 4, 12, 1], print the level and whether
it needs restocking. A level below 5 needs restocking.

Hint: loop over the list and use an if/else inside the loop.
"""

stock_levels = [2, 8, 4, 12, 1]

for stock in stock_levels:
	if stock < 5:
		status = "Restock"
	else:
		status = "Enough"

	print(f"{stock}: {status}")