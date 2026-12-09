# 1. What is a Queue?
# A Queue is a linear data structure that follows:
# FIFO – First In, First Out
# It means the element inserted first will be removed first.

# Think about people standing in a queue at a ticket counter.



# The person who comes first gets served first.

# For example:
# queue = []
# queue.append(10)
# queue.append(20)
# queue.append(30)


# 2. Three important operations
# Operation	Meaning
# Enqueue	    Insert an element at the rear
# Dequeue	    Remove an element from the front
# Peek	    View the front element without removing it

# A. Enqueue
# Add an element to the rear.
# queue = [] 
# queue.append(10)
# queue.append(20)
# queue.append(30)
# print(queue)

# Output:
# [10, 20, 30]


# B. Dequeue
# Remove the first inserted element.
# queue = [10, 20, 30]
# removed = queue.pop(0)
# print(removed)  # 10print(queue)    # [20, 30]



# Important: pop(0) removes the first element, unlike Stack's pop(), which removes the last element.
# C. Peek
# View the front element without removing it.
# queue = [10, 20, 30]
# print(queue[0])

# Output:
# 10
