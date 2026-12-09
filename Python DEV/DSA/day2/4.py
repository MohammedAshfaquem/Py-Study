# Time Complexity of Python List Operations
# This is an important Python interview topic. Let's understand how much time each list operation takes as the list size increases.
# 1. Common list operations
# Assume n is the number of elements in the list.
# Operation	        Time complexity	Explanation
# numbers[i]	    O(1)	Access by index
# numbers[i] = 100	O(1)	Update by index
# numbers.append(100)	O(1)*	Add at the end
# numbers.pop()	O(1)	Remove last element
# numbers.insert(0, 100)	O(n)	Shift existing elements
# numbers.pop(0)	O(n)	Shift remaining elements
# numbers.remove(100)	O(n)	Search and shift
# 100 in numbers	O(n)	Linear search
# numbers.index(100)	O(n)	Search for element
# numbers.count(100)	O(n)	Check every element
# len(numbers)	O(1)	Length is maintained
# numbers.reverse()	O(n)	Swap elements
# numbers.copy()	O(n)	Copy all elements
# numbers.sort()	O(n log n)	Sorting
# numbers[a:b]	O(k)	Copy k sliced elements
# numbers.clear()	O(n)	Remove all references

