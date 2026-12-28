"""Exercise 1: classify a score using conditions.

Ask for a score from 0 to 100. Print "Beginning" below 50,
"Developing" from 50 through 79, and "Ready" for 80 or above.
Assume the entered score is in the 0-to-100 range.

Hint: convert the input to int, then compare it with if/elif/else.
"""

score = int(input("Enter your score (0-100): "))

if score < 50:
	feedback = "Beginning"
elif score <= 79:
	feedback = "Developing"
else:
	feedback = "Ready"

print(feedback)