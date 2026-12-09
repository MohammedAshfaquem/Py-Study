# Sorting Algorithms in Python
# Sorting means arranging elements in a particular order.


# There are three basic sorting algorithms .
# 1. Bubble Sort
# 2. Selection Sort
# 3. Insertion Sort



# 1. Bubble Sort
# Bubble Sort compares two adjacent elements and swaps them if they are in the wrong order.
# The largest element gradually moves to the end of the list in each pass.

# 2. Selection Sort
# Selection Sort finds the smallest element from the unsorted portion and places it at the beginning.
# In simple words: Find the minimum element and put it in the correct position.


# 3. Insertion Sort
# Insertion Sort takes one element at a time and inserts it into its correct position in the already-sorted portion.
# Think about arranging playing cards in your hand. You take one card and insert it into the correct position.

# [5, 3, 8, 1, 2]  
# take 3 compare with 5 swap needed
# take 8 compare with 3 and 5 not swap needed
# take 1 compare with 8,5,3 swap needed 
# take 2 compare with 8,5,3,1 swap needed


# def bubble_sort(arr):
#     n = len(arr)

#     for i in range(n):
#         for j in range(n-1):
#             if arr[j] > arr[j + 1]:
#                 arr[j], arr[j + 1] = arr[j + 1], arr[j]

#     return arr


# print(bubble_sort([5, 3, 8, 1, 2]))



# def selection_sort(arr):
#   n = len(arr)
#   for i in range(n):
#     min = i
#     for j in range(i+1,n):
#       if arr[j] < arr[min]:
#         min=j

#     arr[i],arr[min]=arr[min],arr[i]
        
#   return arr
        


# print(selection_sort([13,14,2,3,12]))


# still not understand insertion

# def insertion(arr):
#     n = len(arr)

#     for i in range(1, n):
#         key = arr[i]
#         j = i - 1

#         while j >= 0 and arr[j] > key:
#             arr[j + 1] = arr[j]
#             j -= 1

#         arr[j + 1] = key

#     return arr


# print(insertion([13, 14, 2, 3, 12]))