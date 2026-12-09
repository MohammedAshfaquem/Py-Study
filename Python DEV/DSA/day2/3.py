# 1. List Slicing
# Slicing means extracting a portion of a list without modifying the original list.
# Syntax
# list_name[start:end:step]

# Parameter	Meaning
# start	Starting index (included)
# end	Ending index (excluded)
# step	How many positions to move

# Example 1: Basic slicing
# numbers = [10, 20, 30, 40, 50, 60]
# print(numbers[1:4])

# Output:
# [20, 30, 40]



# 2. Copying a list
# Now let's understand the difference between:
# - copy()
# - [:]
# Both create a shallow copy of a list.
# Method 1: Using copy()
# numbers = [10, 20, 30]
# new_numbers = numbers.copy()
# new_numbers.append(40)
# print(numbers)
# print(new_numbers)

# Output:
# [10, 20, 30]
# [10, 20, 30, 40]


# The original list remains unchanged.
# Method 2: Using slicing [:]
# numbers = [10, 20, 30]
# new_numbers = numbers[:]
# new_numbers.append(40)
# print(numbers)
# print(new_numbers)



# Output is the same:
# [10, 20, 30]
# [10, 20, 30, 40]







# 3. Important interview concept: Shallow copy
# Consider this example:
# numbers = [[10, 20], [30, 40]]
# new_numbers = numbers.copy()
# new_numbers[0].append(50)
# print(numbers)
# print(new_numbers)



# Output:
# [[10, 20, 50], [30, 40]]
# [[10, 20, 50], [30, 40]]



# Why did the original list also change?

# Because copy() creates a new outer list, but the nested lists inside are still shared.
# This is called a shallow copy.
# For a completely independent copy of nested objects, Python provides deepcopy():
# import copy
# new_numbers = copy.deepcopy(numbers)




# 4. Quick comparison
# Operation	            Creates new list?	            Original affected by append?
# numbers.copy()	        Yes	                            No
# numbers[:]	            Yes	                            No
# new_numbers = numbers	No	                            Yes
# copy.deepcopy(numbers)	Yes, including nested objects	No (for copied nested objects)