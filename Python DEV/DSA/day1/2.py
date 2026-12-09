# 2. Python's Built-in Data Structures
# Python provides four important built-in data structures that you must understand.

# 2.1 List
# A list stores multiple elements in an ordered collection.
# fruits = ["Apple", "Banana", "Orange"]fruits.append("Mango")print(fruits[0])  # Apple
# - Ordered
# - Mutable (can change)
# - Allows duplicates
# - Supports indexing

# 2.2 Tuple
# A tuple stores multiple elements in an ordered collection, but it cannot be modified after creation.
# coordinates = (10, 20)print(coordinates[0])  # 10
# - Ordered
# - Immutable
# - Allows duplicates
# - Supports indexing


# 2.3 Dictionary
# A dictionary stores data as key-value pairs.
# student = {    "name": "John",    "age": 22,    "course": "Python"}print(student["name"])  # John
# - Mutable
# - Stores key-value pairs
# - Keys must be unique
# - Fast average-case lookup by key


# 2.4 Set
# A set stores unique elements.
# numbers = {10, 20, 30, 10}print(numbers)# {10, 20, 30}
# - Mutable
# - No duplicate elements
# - Unordered collection
# - Fast average-case membership checking

# 2.5 Comparison of all four
# Feature	List	Tuple	Dict	Set
# Ordered	Yes	Yes	Yes*	No
# Mutable	Yes	No	Yes	Yes
# Duplicates	Yes	Yes	Keys: No	No
# Indexing	Yes	Yes	By key	No
# Main purpose	Collection	Fixed collection	Key-value mapping	Unique values

# *Dictionaries preserve insertion order in modern Python (3.7+).
# When should you use each?
# Imagine you're building a student management system.
# - List: Store all student names.
# - Tuple: Store a fixed coordinate pair.
# - Dictionary: Store student details using keys.
# - Set: Store unique course names or remove duplicates.
