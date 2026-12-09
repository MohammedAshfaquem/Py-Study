# 3. Algorithm Efficiency – Time & Space Complexity
# This is one of the most important concepts in DSA.
# Imagine you have two Python functions that solve the same problem.
# Both produce the correct result, but one takes 1 second and the other takes 10 seconds.

# Which one would you choose?
# Obviously, the faster one, assuming other factors are comparable.
# But how do we measure algorithm efficiency independently of the computer's processor and hardware?

# That's where time and space complexity come in.
# 3.1 What is Time Complexity?
# Time complexity:  how the execution time of a program increases when the input size increases.
# Let's take an example.
# def print_numbers(numbers):
#   for num in numbers:
#   print(num)

# Suppose:
# - Input has 5 elements → loop runs 5 times.
# - Input has 100 elements → loop runs 100 times.
# - Input has 1,000 elements → loop runs 1,000 times.
# The number of operations increases proportionally with input size.

# Therefore, its time complexity is:
# O(n) – Linear Time
# Here, n represents the input size.

# 3.2 What is Space Complexity?
# Space complexity describes how much additional memory an algorithm needs as input size increases.

# Example 1:
# def get_first(numbers):
#   return numbers[0]


# This function uses a fixed amount of extra memory, regardless of the list size.
# Space complexity: O(1).

# Example 2:
# def duplicate_list(numbers):
#   result = []    
#   for num in numbers:
#       result.append(num)
#   return result


# This function creates a new list containing all the elements.
# If the input has 100 elements, the new list has 100 elements.
# If the input has 10,000 elements, the new list has 10,000 elements.

# 3.3 Time vs Space Complexity
# Time Complexity	            Space Complexity
# Measures growth in operations	Measures growth in memory
# Focuses on execution work	    Focuses on memory usage
# Example: Searching	        Example: Creating another list


# Space Complexity: Total memory used by an algorithm, including input memory and additional memory.
# Auxiliary Space Complexity: Only the extra memory used by an algorithm, excluding input memory.


# Example 1: O(1) Auxiliary Space
# def get_sum(numbers):
#   total = 0
#   for num in numbers:
#   total += num
# return total


# Suppose input contains 100 numbers.
# - Input memory: O(n)
# - Additional memory (total): O(1)
# - Space Complexity: O(n)
# - Auxiliary Space Complexity: O(1)
# Example 2: O(n) Auxiliary Space
# def duplicate_list(numbers):
#   result = []    
#   for num in numbers:
#       result.append(num)
#   return result


# Suppose input contains 100 numbers.
# - Input memory: O(n)
# - Additional memory (result): O(n)
# - Space Complexity: O(n)
# - Auxiliary Space Complexity: O(n)
