# Q1. What is a Linked List?

# Explain:
# - What is a linked list?
# - What is a node?
# - What are data and next?
# - What is the purpose of head?

# Q2. Singly vs Doubly Linked List

# Explain the differences between singly and doubly linked lists

# Q3. Node class and references

# Predict the output:
# class Node:    
#     def __init__(self, data):        
#         self.data = data        
#         self.next = None
#         node1 = Node(10)
#         node2 = Node(20)
#         node1.next = node2
#         print(node1.data)
#         print(node1.next.data)
#         print(node2.next)



# Explain why each output occurs.

# Q4. Linked List Traversal

# Given:
# Head
#  |
#  v
# [10] ---> [20] ---> [30] ---> None


# Explain how you traverse the linked list to find 30. Why can't you directly use head[2]?

# Q5. Array vs Linked List

# Compare Python lists (dynamic arrays) and linked lists based on:
# - Memory organization
# - Index access
# - Insertion
# - Deletion
# - Searching
# Medium Questions (Q6–Q10)
# 4 marks each
# Q6. Implement Singly Linked List Insertion

# Implement a SinglyLinkedList class with:
# - Node class
# - insert(data) to insert at the end
# - display() to print all elements
# Test with:
# ll.insert(10)ll.insert(20)ll.insert(30)



# Expected output:
# 10 -> 20 -> 30 -> None


# Explain the time complexity of insertion.

# Q7. Implement Delete Operation

# Implement:
# def delete(self, target):



# Delete a node containing the given value.

# Test:
# Before: 10 -> 20 -> 30 -> None
# Delete: 20
# After:  10 -> 30 -> None


# Handle:
# - Empty linked list
# - Deleting the head
# - Deleting the middle or last node
# - Value not found
# Q8. Implement Search Operation

# Implement:
# def search(self, target):



# For this linked list:
# 10 -> 20 -> 30 -> 40 -> None


# Search for 30 and 50.

# Return True if found and False otherwise.

# Explain best-case and worst-case time complexity.

# Q9. Convert Python List ↔ Linked List

# Implement two functions:
# def array_to_linked_list(numbers):
#      pass
# 
# def linked_list_to_array(linked_list):
#   pass



# Test:
# numbers = [10, 20, 30, 40]



# Convert it into a linked list and then back into a Python list.

# Explain the time and space complexity of both conversions.

# Q10. Implement Doubly Linked List Operations

# Create a DoublyNode and DoublyLinkedList class.

# Implement:
# - insert_front(data)
# - delete_last()
# Test:
# dll.insert_front(10)dll.insert_front(20)dll.insert_front(30)



# Then call:
# dll.delete_last()



# Expected remaining list:
# 30 <-> 20 <-> None


# Explain how prev, next, head, and tail are updated.
# Hard Questions (Q11–Q15)
# 4 marks each
# Q11. Floyd's Cycle Detection Algorithm

# Implement cycle detection using Floyd's algorithm.

# Given:
# 10 -> 20 -> 30 -> 40
#       ^          |
#       |__________|


# Explain:
# - Slow pointer
# - Fast pointer
# - Why they eventually meet if a cycle exists
# - Time and auxiliary space complexity
# Q12. Reverse a Singly Linked List

# Implement:
# def reverse_linked_list(head):    pass



# Input:
# 10 -> 20 -> 30 -> 40 -> None


# Expected output:
# 40 -> 30 -> 20 -> 10 -> None


# Use three pointers:
# - previous
# - current
# - next_node
# Explain how the links change at each iteration.

# Q13. Find the Middle Node

# Implement a function to find the middle node of a singly linked list using two pointers.

# Example:
# 10 -> 20 -> 30 -> 40 -> 50 -> None


# Expected:
# 30


# Requirements:
# - Do not calculate the length first.
# - Use slow and fast pointers.
# - Explain the time and space complexity.
# Q14. Delete a Node Without Head Reference

# You are given access only to a node that must be deleted, not the head of the linked list.

# Example:
# 10 -> 20 -> 30 -> 40 -> None


# You receive a reference to the node containing 20.

# Delete that node without traversing from the head.

# Explain how you can achieve this and why the method cannot delete the last node.

# Q15. Linked List vs Array — Real-World Design

# Imagine you're building a music player playlist.

# You need:
# - Move to the next song.
# - Move to the previous song.
# - Insert a new song.
# - Delete a song.
# - Navigate through the playlist.
# Answer:
# 1. Would you choose a singly or doubly linked list? Why?
# 2. Why might a Python list also be a reasonable choice?
# 3. Compare the time complexity of important operations.
# 4. What are the memory trade-offs?


# Question
# What is the purpose of these two lines when inserting a node at the beginning of a Singly Linked List?
# node5.next = self.head
# self.head = node5

# Answer
# First line:
# node5.next = self.head
# Connects the new node (5) to the existing first node (10). The head still points to node 10.

# Second line:
# self.head = node5
# Updates the head to point to the new node (5).

# Final linked list:
# 5 → 10 → 20 → 30 → None