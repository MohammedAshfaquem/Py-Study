# # 1. sorted()
# # - A built-in Python function.
# # - Returns a new sorted list.
# # - Does not modify the original iterable.
# # - Works with lists, tuples, strings, sets, etc. (returns a list).

# # numbers = [5, 2, 8, 1]
# # result = sorted(numbers)
# # print(result)   # [1, 2, 5, 8]
# # print(numbers)  # [5, 2, 8, 1]



# 2..sort()
# - A list method.
# - Sorts the original list directly (in-place).
# - Returns None.
# - Works only with lists.

# numbers = [5, 2, 8, 1]
# result = numbers.sort()
# print(numbers)  # [1, 2, 5, 8]
# print(result)   # None



# Key Differences
# Feature	sorted()	.sort()
# Type	Built-in function	List method
# Returns	New sorted list	None
# Modifies original?	No	Yes
# Works with	Any iterable	Lists only
# Sorting	Ascending by default	Ascending by default

# Descending Order
# Both support reverse=True.

# Using key
# Both support key to customize sorting.

# names = ["Ashfaq", "Ali", "Mohammed"]
# print(sorted(names, key=len))# ['Ali', 'Ashfaq', 'Mohammed']



# Remember for interviews:
# - sorted() → Creates and returns a new sorted list.
# - .sort() → Modifies the original list and returns None.
# - Both use Timsort, with average and worst-case time complexity of O(n log n).