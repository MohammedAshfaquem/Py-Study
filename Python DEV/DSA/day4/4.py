# Collections.deque – Short Notes
# 1. What is deque?
# - Deque means Double-Ended Queue.
# - It is available in Python's collections module.
# - We can add and remove elements from both ends.
# - It is efficient for implementing Stack and Queue.
# 2. Import deque
# from collections import deque
# d = deque()

# 3. Important Methods
# Method	         Meaning
# append(x)	         Add element at right
# appendleft(x)  	 Add element at left
# pop()        	     Remove element from right
# popleft()   	     Remove element from left
# len(d)	         Get number of elements

# 4. Using deque as Stack
# - Stack follows LIFO.
# - append() → Push.
# - pop() → Remove top element.
# - d[-1] → Peek.
# stack = deque()
# stack.append(10)
# stack.append(20)
# stack.append(30)
# stack.pop()  # Removes 30stack[-1]    # Peek: 20



# 5. Using deque as Queue
# - Queue follows FIFO.
# - append() → Enqueue.
# - popleft() → Dequeue.
# - d[0] → Peek.
# queue = deque()
# queue.append(10)
# queue.append(20)
# queue.append(30)
# queue.popleft()  # Removes 10queue[0]         # Peek: 20



# 6. List vs deque
# Operation	List	Deque
# Add at end	O(1)*	O(1)
# Remove at end	O(1)	O(1)
# Add at beginning	O(n)	O(1)
# Remove at beginning	O(n)	O(1)

# *List append is O(1) amortized.
# 7. Important Interview Points
# - Stack → LIFO.
# - Queue → FIFO.
# - Deque → Double-ended operations.
# - pop(0) in List takes O(n).
# - popleft() in deque takes O(1).
# - Deque is generally preferred for Queue implementation.
# 8. Time Complexity
# Operation	Complexity
# append()	O(1)
# appendleft()	O(1)
# pop()	O(1)
# popleft()	O(1)
# Peek at either end	O(1)

# Interview definition:

# "collections.deque is a Python data structure that supports efficient insertion and deletion from both ends. It can be used to implement Stack and Queue efficiently."