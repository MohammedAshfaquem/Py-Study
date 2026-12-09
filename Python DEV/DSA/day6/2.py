# 1. What is a Hash Collision?
# A Hash Collision occurs when two different keys produce the same hash value.


# 2. Why does it happen?
# - A Hash Function converts keys into hash values.
# - Different keys can sometimes produce the same hash value.
# - This happens because the number of possible keys can be much larger than the available hash values or table positions.


# 3. How are collisions handled?
# 1. Chaining
# - Store multiple key-value pairs in the same bucket.
# - Usually uses a linked list or another collection.

# 2. Open Addressing
# - If a position is already occupied, find another available position in the table.


# 4. Advantages and Disadvantages
# - Hash Tables provide fast lookup on average: O(1).
# - Collisions can reduce performance.
# - In the worst case, operations can take O(n).