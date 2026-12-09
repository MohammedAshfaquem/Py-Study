# 1. Linear Search
# What is Linear Search?

# Linear Search is a searching algorithm that checks each element one by one until it finds the target element.


# T1. Can Binary Search work on an unsorted list?
# No. It gives wrong results, because the “go left or right” decision depends on sorted order.


# T6. Which data structure is Binary Search not suitable?
# Linked List. There is no direct access to the middle, so finding mid takes O(n) and the benefit is lost.



























# Bubble sort optimize Q
# If Bubble Sort sorts a list in 3 passes, but the outer loop is set to run 5 times, can we stop the remaining iterations?
# Answer: Yes. We can use a swapped variable. If no swapping happens during a pass, we use break to stop the outer loop



# def bubble_sort(arr):
#     n = len(arr)

#     for i in range(n):
#         swapped = False

#         for j in range(n - i - 1):
#             if arr[j] > arr[j + 1]:
#                 arr[j], arr[j + 1] = arr[j + 1], arr[j]
#                 swapped = True

#         if not swapped:
#             break

#     return arr
# print(bubble_sort([5, 3, 8, 1, 2]))