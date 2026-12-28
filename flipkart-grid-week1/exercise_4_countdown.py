"""Exercise 4: count down with a while loop.

Ask for a positive whole number. Print a countdown from that number
to 1, then print "Go!".

Hint: a while loop needs a condition that eventually becomes false.
"""

countdown = int(input("Enter a positive whole number: "))

while countdown > 0:
	print(countdown)
	countdown -= 1

print("Go!")