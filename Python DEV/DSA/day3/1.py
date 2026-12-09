# 1. What is a Linked List?
# A linked list is a linear data structure where elements are stored in separate objects called nodes.

# Each node contains:
# 1. Data — the actual value.
# 2. Pointer/reference — a reference to the next node.
# Unlike a Python list, linked-list nodes do not need to be stored next to each other in memory.
# Head
#  |
#  v
# [10 | next] ---> [20 | next] ---> [30 | None]


# - Head points to the first node.
# - The first node points to the second node.
# - The second node points to the third node.
# - The last node points to None, meaning there are no more nodes.
# Important: A linked list doesn't directly access an element by index like numbers[2].
# It must follow the references from the head until it reaches the required node.


# 2. Singly Linked List vs Doubly Linked List
# There are two common types.
# Singly Linked List
# Each node contains data and a reference to the next node.
# You can move only forward.

# Step 1: Create a Node
# class Node:    
#     def __init__(self, data):
#         self.data = data
#         self.next = None

# Step 2: Create nodes
# node1 = Node(10)
# node2 = Node(20)
# node3 = Node(30)

# Step 3: Connect nodes
# node1.next = node2
# node2.next = node3

# Now:
# node1          node2          node3
#   |              |              |
#   v              v              v
# [10 | next] → [20 | next] → [30 | None]

# Here, node1 is the head of our linked list.

# Step 4: Traverse the linked list

# Traversal means visiting every node one by one.
# current = node1
# while current is not None:
#     print(current.data)
#     current = current.next

# Output:
# 10
# 20
# 30


# Doubly Linked List
# Each node contains:
# - Previous node reference (prev)
# - Data
# - Next node reference (next)

# You can move both forward and backward.

# Implement a Doubly Linked List node
# class Node:    
#     def __init__(self, data):
#         self.data = data
#         self.prev = None
#         self.next = None



# Connect three nodes:
# node1 = Node(10)
# node2 = Node(20)
# node3 = Node(30)
# node1.next = node2
# node2.prev = node1
# node2.next = node3
# node3.prev = node2



# Now you can traverse in both directions.

# Forward:
# current = node1
# while current:    
#     print(current.data)
#     current = current.next



# Backward:
# current = node3

# while current:
#     print(current.data)
#     current = current.prev

# Comparison
# Feature	              Singly	 Doubly
# References per node	  Next	     Previous and next
# Forward traversal	      Yes	     Yes
# Backward traversal	  No	     Yes
# Memory usage	          Lower	     Higher
# Insert/delete	          Simpler  	 More pointer update