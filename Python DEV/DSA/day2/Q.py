

# Easy

# 1. What is an array? Explain how a Python list works as a dynamic array.
# 2. Which are the main list operations? with examples.
# 3.1. What is the time complexity of list numbers[3]?
# O(1) why?
# 4. Slicing: What will be the output?
#    numbers = [10, 20, 30, 40, 50, 60]
#    print(numbers[1:4])
#    print(numbers[:3])
#    print(numbers[::2])
#    print(numbers[::-1])
# 5. Copying: What is the difference between list.copy() and list[:]? Are they deep copies or shallow copies?
# import copy

# a = [1, [2, 3]]

# shallow = copy.copy(a)
# deep = copy.deepcopy(a)

# a[1][0] = 99

# print(a)         # [1, [99, 3]]
# print(shallow)   # [1, [99, 3]]  <- changed too
# print(deep)      # [1, [2, 3]]   <- not changed


# Medium

# 6. Manual insertion: Write a Python function to insert an element at a given index without using insert(). Explain the time and auxiliary space complexity.
# 7. Manual deletion: Write a Python function to delete an element at a given index without using remove() or pop(index). Explain its complexity.
# 8. Manual search: Implement linear search without using the in operator or index() method. Explain its best-case and worst-case time complexity.
# 9. Manual reversal: Reverse a list without using reverse() or slicing ([::-1]). Explain how the two-pointer approach works.

# 10. Complexity analysis: Identify the time complexity and auxiliary space complexity of each operation.
# Operation	Complexity?
# numbers[2]	?
# numbers.append(10)	?
# numbers.insert(0, 10)	?
# numbers.pop()	?
# numbers.pop(0)	?
# 10 in numbers	?
# numbers.copy()	?
# numbers.reverse()	?

# Hard

# 11. Two Sum – LeetCode

# Given:
# numbers = [2, 7, 11, 15]
# target = 9

# Write an optimized function that returns the indices of two numbers whose sum equals the target.
# Explain why a dictionary is useful and analyze time and space complexity.
# LeetCode – Two Sum

# 12. Merge Sorted Array – LeetCode

# Given:
# nums1 = [1, 2, 3, 0, 0, 0]
# m = 3
# nums2 = [2, 5, 6]
# n = 3

# Merge both arrays into nums1 in sorted order without creating another array.
# Explain the three-pointer approach and complexity.
# LeetCode – Merge Sorted Array

# 13. Remove Duplicates – LeetCode

# Given a sorted list:
# numbers = [1, 1, 2, 2, 3, 3, 4]

# Remove duplicates in place using O(1) auxiliary space.
# Return the number of unique elements. Explain the two-pointer approach.
# LeetCode – Remove Duplicates


# 15. Shallow Copy and Nested Lists

# Predict the output and explain why:
# original = [[1, 2], [3, 4]]
# copied = original.copy()
# original[0].append(99)
# original.append([5, 6])
# print(original)
# print(copied)




