# Stack & Queue: Study Sheet
# Section 1: Theory

# Q1. What is a Stack? (LIFO)
# Last In, First Out: the last item added is removed first.
# Items are added and removed from the top only.
# Example: pile of plates, Undo, browser Back button.

# Q2. What is a Queue? (FIFO)
# First In, First Out: the first item added is removed first.
# Items are added at the rear and removed from the front.
# Example: ticket line, printer jobs.

# Q3. Enqueue, Dequeue, Peek
# Enqueue: add an item at the rear.
# Dequeue: remove an item from the front.
# Peek: view the front item without removing it.

# Q4. Stack vs Queue
# Stack uses LIFO, Queue uses FIFO.
# Stack adds and removes from the same end (top). Queue adds at the rear and removes from the front.
# Stack operations: push, pop. Queue operations: enqueue, dequeue.

# Q5. What is collections.deque?
# A double-ended queue: add and remove from both ends.
# append(), appendleft(), pop(), popleft() are all O(1).
# Used because popleft() is O(1), while list.pop(0) is O(n).

# Q6. Circular Queue: what and why?
# A FIFO queue where the last position connects back to the first.
# In a normal queue, freed spaces at the front are wasted.
# A circular queue reuses those spaces, so no space is wasted.
# Wrap-around formula: index = (index + 1) % capacity

# Q7. List vs Deque
# List is a dynamic array. Deque is a double-ended queue.
# list.pop(0) is O(n) because all elements shift left.
# deque.popleft() is O(1) because nothing shifts.
# Stack: List or Deque (both fine). Queue: Deque is better.

# Q8. Why use Deque if List can do Stack and Queue?
# Removing from the start of a list takes O(n) due to shifting.
# Deque adds and removes from both ends in O(1).
# So Deque is more efficient for queues.

# Q9. Does Deque follow LIFO or FIFO?
# Neither strictly.
# It allows add and remove at both ends.
# So it can work as a Stack (LIFO) or a Queue (FIFO).
# Section 2: Practical

# Stack using deque

# Q10. What happens when we remove the first element from a List?
# The first element is removed.
# All remaining elements shift one position to the left.
# This takes O(n) time.

# Q11. What happens when we remove the first element from a Deque?
# The first element is removed using popleft().
# Deque just moves its internal front position.
# The remaining elements are not shifted, so it takes O(1) time.


# Q12. Which is better for Stack implementation: List or Deque?
# Both are good.
# List and Deque both support adding and removing at the end in O(1).
# List uses append() and pop(). Deque also uses append() and pop().


# Q13. Which is better for Queue implementation: List or Deque?
# Deque is better.
# deque.popleft() takes O(1).
# list.pop(0) takes O(n) because all remaining elements shift left.
# So for a queue, where we remove from the front often, Deque is the right choice.

# python
# from collections import deque

# class Stack:
#     def __init__(self):
#         self.items = deque()

#     def push(self, item):
#         self.items.append(item)

#     def pop(self):
#         if self.is_empty():
#             return "Stack is empty"
#         return self.items.pop()

#     def peek(self):
#         if self.is_empty():
#             return "Stack is empty"
#         return self.items[-1]

#     def is_empty(self):
#         return len(self.items) == 0

# Queue using deque

# python
# from collections import deque

# class Queue:
#     def __init__(self):
#         self.items = deque()

#     def enqueue(self, item):
#         self.items.append(item)

#     def dequeue(self):
#         if self.is_empty():
#             return "Queue is empty"
#         return self.items.popleft()

#     def peek(self):
#         if self.is_empty():
#             return "Queue is empty"
#         return self.items[0]

#     def is_empty(self):
#         return len(self.items) == 0

# Circular Queue (fixed capacity)

# python
# class CircularQueue:
#     def __init__(self, capacity):
#         self.capacity = capacity
#         self.queue = [None] * capacity
#         self.front = 0
#         self.rear = -1
#         self.size = 0

#     def is_empty(self):
#         return self.size == 0

#     def is_full(self):
#         return self.size == self.capacity

#     def enqueue(self, item):
#         if self.is_full():
#             print("Queue is full")
#             return
#         self.rear = (self.rear + 1) % self.capacity
#         self.queue[self.rear] = item
#         self.size += 1

#     def dequeue(self):
#         if self.is_empty():
#             print("Queue is empty")
#             return None
#         item = self.queue[self.front]
#         self.queue[self.front] = None
#         self.front = (self.front + 1) % self.capacity
#         self.size -= 1
#         return item

#     def peek(self):
#         if self.is_empty():
#             print("Queue is empty")
#             return None
#         return self.queue[self.front]

# Key points for the circular queue:

# Full when size == capacity.
# Empty when size == 0.
# % makes front and rear wrap around to the start.

