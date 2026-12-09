# 1. Big O Notation
# Big O notation is a mathematical way to describe how an algorithm's time or space requirements grow as the input size increases.
# It helps us compare algorithms without depending on a specific computer.

# There are several common complexities.


# 2. Big Omega (Ω) – Lower Bound
# - Represents the minimum growth rate of an algorithm.
# - Describes a lower bound on the algorithm's time complexity.
# Example:
# for i in range(n):
#     print(i)
# - The loop executes n times.
# - Complexity: Ω(n)

# 3. Big Theta (Θ) – Tight Bound
# - Represents both the upper and lower bounds.
# - When Big O and Big Omega have the same growth rate, we use Big Theta.
# Example:
# for i in range(n):
#     print(i)

# - Upper Bound: O(n)
# - Lower Bound: Ω(n)
# - Tight Bound: Θ(n)
# Remember:
# - Ω → Lower Bound
# - Θ → Tight Bound (Upper and Lower Bounds match)


# Common Big O complexities
# O(1) – Constant
# Very efficient
# Execution work remains approximately constant regardless of input size.
# def get_first(numbers):
#     return numbers[0]

# Whether the list contains 10 or 1 million elements, only one element is accessed.


# O(log n) – Logarithmic
# Input is reduced significantly at each step.
# def binary_search(arr, target):    
#     left, right = 0, len(arr) - 1    
#     while left <= right:        
#         mid = (left + right) // 2        
#         if arr[mid] == target:            
#             return mid        
#         elif arr[mid] < target:            
#             left = mid + 1        
#         else:            
#             right = mid - 1    
#     return -1



# Binary search eliminates approximately half the remaining search space each iteration. The list must be sorted.


# O(n) – Linear

# Work increases proportionally with input size.
# def print_all(numbers):    
#     for num in numbers:        
#         print(num)



# If the input doubles, the number of loop iterations doubles.


# O(n²) – Quadratic
# Can become expensive

# Usually occurs with nested loops over the same input.
# def print_pairs(numbers):    
#     for i in numbers:        
#         for j in numbers:            
#             print(i, j)



# If there are 10 elements, there are 100 pairs. If there are 100 elements, there are 10,000 pairs.


# O(n log n) – Linearithmic

# Common in efficient sorting algorithms.
# numbers = [50, 20, 10, 40, 30]
# numbers.sort()



# Python's built-in sorting uses Timsort, with O(n log n) worst-case time complexity.


# 4.2 Understanding the growth visually
# Here is an approximate comparison of operation counts.

# For an input size of n:
# Input size	O(1)	O(log n)	O(n)	O(n²)
# 10	1	3	10	100
# 100	1	7	100	10,000
# 1,000	1	10	1,000	1,000,000
# 10,000	1	14	10,000	100,000,000

# These are illustrative counts, not exact execution measurements.
# The key takeaway: As input grows, O(n²) becomes much more expensive than O(n).


