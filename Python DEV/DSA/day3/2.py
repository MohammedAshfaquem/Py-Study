# 3. Node class and pointer references
# Before building a linked list, we need a Node class.

# single Node
# class Node:    
#     def __init__(self, data):
#         self.data = data
#         self.next = None



# Let's understand it:
# node1 = Node(10)
# node2 = Node(20)
# node1.next = node2


# ]Doubly Linked List node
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


# Here:
# - node1.data gives 10.
# - node2.data gives 20.
# - node1.next references node2.
# - node2.next is None.
# In Python, next is not a special keyword here. It is just an attribute holding a reference to another node.