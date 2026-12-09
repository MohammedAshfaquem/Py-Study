# Algorithmic Optimization vs Pythonic Optimization
# This is another important distinction.

# Let's understand it using an example.

# Suppose you want to check whether a list contains duplicate elements.
# Approach 1 – Using nested loops
# def has_duplicates(numbers):
#   for i in range(len(numbers)):
#       for j in range(i + 1, len(numbers)):
#           if numbers[i] == numbers[j]:
#           return True    return False

# Time complexity: O(n²) in the worst case.
# Approach 2 – Using a set
# def has_duplicates(numbers):
#   return len(numbers) != len(set(numbers))



# Average-case time complexity: O(n).

# Why?
# A set stores unique elements. When duplicates are removed, the length changes.
# This is an example of algorithmic optimization because we changed the approach to reduce complexity.


# What is Pythonic optimization?
# Pythonic optimization means writing code in a clean, readable and idiomatic Python style, often using Python's built-in features.

# For example:
# # Traditional approach
# result = []
# for i in range(10):
#     result.append(i * 2

# Pythonic approach
# result = [i * 2 for i in range(10)]



# Both have O(n) time complexity.

# The second approach is more concise and idiomatic Python. It is not necessarily asymptotically faster.
# Difference
# Algorithmic optimization	Pythonic optimization
# Improves the underlying approach	Improves Python code style and implementation
# Can reduce complexity	May improve readability and sometimes speed
# Example: O(n²) to O(n)	Example: List comprehension

# Remember: A Pythonic solution is not automatically an algorithmically efficient solution.