# Circular Queue – Short Notes
# 1. What is Circular Queue?
# - A type of queue that follows FIFO (First In, First Out).
# - The last position is connected to the first position.
# - It allows us to reuse empty spaces in an array.

# 2. Why do we need Circular Queue?
# - In a normal queue, deleted positions at the beginning may be wasted.
# - Circular Queue reuses those empty positions.
# - It avoids unnecessary space wastage.

# 3. Important Operations
# Operation	Meaning
# Enqueue	    Add an element at rear
# Dequeue	    Remove an element from front
# Peek	    View the front element
# isFull()	Check whether queue is full
# isEmpty()	Check whether queue is empty