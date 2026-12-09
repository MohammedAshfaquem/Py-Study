# 1. What is a Hash Table?
# A Hash Table is a data structure that stores data in key-value pairs and allows us to search,
# insert, and delete data quickly using keys.



# eg:
# student = {
#     "name": "Ashfaq",
#     "age": 21,
#     "course": "Python"
# }

# 2. How does a Hash Table work?
# 1. We provide a key.
# 2. A hash function converts the key into a hash value.
# 3. The hash value helps determine where the data is stored.
# 4. We use the key to retrieve the value quickly.


# 1. What is a Hash Function?
# A Hash Function is a function that converts an input (key) into a hash value (integer).
# This hash value helps a Hash Table determine where data should be stored.


# 2. How does it work?
# 1. Takes a key as input.
# 2. Processes the key.
# 3. Generates a hash value.
# 4. The Hash Table uses that value to determine a storage location.

# 3. Python Example
# Python provides a built-in hash() function.
# It returns an integer hash value.



# 4. Hash Function vs Hash Table
# Hash Function	                  Hash Table
# Converts key into hash value	  Stores data
# Calculates hash	                  Uses hash to locate data
# Helps determine location	      Manages key-value pairs