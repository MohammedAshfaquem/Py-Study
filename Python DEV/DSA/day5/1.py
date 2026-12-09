
# Searching Algorithams
# 1. Linear Search
# Linear Search is a searching algorithm that checks each element one by one until it finds the target element.

# numbers = [10, 20, 30, 40, 50]
# target = 30

# for i in range(len(numbers)):
#     if numbers[i] == target:
#         print("Found at index:", i)
#         break
    
# 2. Binary Search
# Binary Search is a searching algorithm that repeatedly divides the search range into half to find the target element.


# numbers = [10, 20, 30, 40, 50, 60, 70]

# target = 60

# left = 0
# right = len(numbers) - 1

# while left <= right:
#     mid = (left + right) // 2

#     if numbers[mid] == target:
#         print("Found at index:", mid)
#         break

#     elif numbers[mid] < target:
#         left = mid + 1

#     else:
#         right = mid - 1
        
        
# 3. Linear Search vs Binary Search
# Feature	                Linear	    Binary
# Searching	            One by one	Half by half
# Sorted data required?	No	        Yes
# Best case	            O(1)	    O(1)
# Worst case	            O(n)	    O(log n)
# Large datasets	        Slower	    Faster


# T1. Can Binary Search work on an unsorted list?
# No. It gives wrong results, because the “go left or right” decision depends on sorted order.


# T6. Which data structure is Binary Search bad for?
# Linked List. There is no direct access to the middle, so finding mid takes O(n) and the benefit is lost.


# T7. Does Python have a built-in binary search?
# Yes, the bisect module: bisect.bisect_left(arr, target).