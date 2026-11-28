# Bug reports for exercise2.py

Line: 3
Problem: The condition checks if the grade is "greater than 5" but the docstring says "5 or more", which means >= 5. It should use >= instead of >.
Example: 5, actual result: False, expected result: True
Fix: return grade >= 5

Line: 8
Problem: The function requires at least 8 characters but uses > 8, which means 9 or more. It should use >= 8 to include exactly 8 characters.
Example: "abcdefg1", actual result: False, expected result: True
Fix: return len(password) >= 8 and any(c.isdigit() for c in password)

Line: 13
Problem: The clamp function incorrectly uses min(x, low) and then max(low, min(x, low)), which results in always returning low. It should be max(low, min(x, high)).
Example: x=3, low=0, high=5, actual result: 0, expected result: 3
Fix: return max(low, min(x, high))
