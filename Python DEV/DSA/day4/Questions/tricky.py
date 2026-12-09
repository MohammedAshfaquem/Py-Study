# TRICKY. 
# 1.Is deque[5] (indexing in the middle) O(1) like a list?

# No. Deque indexing in the middle is O(n).
# List indexing is O(1).
# Deque is fast only at the two ends, not in the middle.


# T2. What happens if you call pop() on an empty stack or popleft() on an empty deque?
# Python raises an IndexError.
# That is why we check is_empty() first in our code.


# T3. Deque has maxlen. What happens when it is full and you append?

# The item at the opposite end is dropped automatically.
# Example: deque([1,2,3], maxlen=3), then append(4) gives deque([2,3,4]).
# It behaves like a simple circular buffer.

# T4. Which is faster for a queue of 1 million items, list or deque?

# Deque, by a huge margin.
# With a list, every pop(0) shifts up to 1 million elements.

# T5. What is the time complexity of operations in a Deque? Is it O(1) everywhere?

# No. Deque is O(1) only at the two ends (front and rear).
# Adding or removing at the front or rear takes O(1):
# append(), appendleft(), pop(), popleft()
# Working in the middle takes O(n):
# d[i] (access), insert(i, x), remove(x), del d[i]
# Reason: a deque is stored as a chain of small blocks, so reaching the middle means walking through the blocks, and insert or remove also moves elements.
# Indexing near either end, like d[0] or d[-1], is still fast.

# T6. How is Deque different from List in time complexity?

# List: access by index is O(1), but removing from the front is O(n).
# Deque: removing from the front is O(1), but access in the middle is O(n).
# So use List when you need fast indexing, and Deque when you add or remove at both ends (queue, stack).