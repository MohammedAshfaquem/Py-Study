# 1. Python Dictionary (dict)
# Definition: A Dictionary is a data structure that stores data in key-value pairs.

# How Dictionary works internally:
# 1. Python calculates a hash value for the key using a Hash Function.
# 2. It uses the hash to find the appropriate location in its internal Hash Table.
# 3. It stores the key and its corresponding value.
# 4. When retrieving a value, Python uses the key's hash to locate it.



# 2. Python Set (set)
# Definition: A Set is a data structure that stores unique elements. It does not allow duplicate values.

# How Set works internally:
# 1. Python calculates a hash value for each element.
# 2. It uses the hash to find the appropriate location in its internal Hash Table.
# 3. Before inserting an element, Python checks whether an equal element already exists.
# 4. Duplicate elements are not added.

# 3. Dictionary vs Set
# Feature	Dictionary	Set
# Stores	Key-value pairs	Unique values
# Internal structure	Hash Table	Hash Table
# Duplicates	Keys must be unique	Elements must be unique
# Access	Using keys	Membership checking
# Example	{"age": 21}	{10, 20, 30}