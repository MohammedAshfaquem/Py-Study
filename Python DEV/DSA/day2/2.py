# 1. Insert an element manually
# Goal: Insert an element at a particular position.
# def insert_element(numbers, position, value):
#   numbers.append(None)    
#   for i in range(len(numbers) - 1, position, -1):
#       numbers[i] = numbers[i - 1]    
#       numbers[position] = value    
#   return numbers
# 
# print(insert_element([10, 20, 30, 40], 2, 25))

# Output:
# [10, 20, 25, 30, 40]

# How it works:
# - Create an empty slot at the end.
# - Shift elements to the right.
# - Insert the new value at the required position.
# Time: O(n)
#  Auxiliary Space: O(1)*

# This implementation modifies the original list; 
# append(None) may trigger internal resizing.


# 2. Delete an element manually
# Goal: Delete an element at a particular position.
# def delete_element(numbers, position):
#   for i in range(position, len(numbers) - 1):        
#       numbers[i] = numbers[i + 1]    
#       numbers.pop()    
#    return numbers
# print(delete_element([10, 20, 30, 40], 1))

# Output:
# [10, 30, 40]

# How it works:
# - Shift elements to the left.
# - Remove the last element.

# 3. Search an element manually
# Goal: Find whether an element exists in a list.
# def search_element(numbers, target):
#   for i in range(len(numbers)):
#       if numbers[i] == target:
#           return i    
#       return -1
# print(search_element([10, 20, 30, 40], 30))

# Output:
# 2

# How it works:
# - Check each element one by one.
# - If found, return its index.
# - Otherwise, return -1.

# 4. Reverse a list manually
# Goal: Reverse the elements without using reverse() or slicing.
# def reverse_list(numbers):
#   left = 0
#   right = len(numbers) - 1
#   while left < right:
#       numbers[left], numbers[right] = numbers[right], numbers[left]
#       left += 1        
#       right -= 1    
#   return numbers
# print(reverse_list([10, 20, 30, 40]))



# Output:
# [40, 30, 20, 10]



# How it works:
# - Take the first and last elements.
# - Swap their positions.
# - Move towards the middle.
# - Stop when both pointers meet4. Reverse a list manually
# Goal: Reverse the elements without using reverse() or slicing.


