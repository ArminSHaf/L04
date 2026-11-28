# Bug reports for exercise3.py

Line: 3
Problem: The function returns sum(numbers) / len(numbers), which will cause a ZeroDivisionError when the list is empty because len(numbers) will be 0.
Example: [], actual result: ZeroDivisionError, expected result: 0
Fix: return sum(numbers) / len(numbers) if numbers else 0

Line: 8
Problem: The function uses split()[0] which will raise an IndexError if the text is empty or has no words, as split() on an empty string returns an empty list, and accessing index 0 fails.
Example: "", actual result: IndexError, expected result: ""
Fix: return text.split()[0] if text.split() else ""

Line: 13
Problem: The function divides by total, which will cause a ZeroDivisionError when total is 0. The docstring says the result is 0 if total is 0, but the code does not handle this case.
Example: part=5, total=0, actual result: ZeroDivisionError, expected result: 0
Fix: return part / total * 100 if total != 0 else 0
