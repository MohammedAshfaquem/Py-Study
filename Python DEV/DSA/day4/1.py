# 1. What is a Stack?
# A Stack is a linear data structure that follows:
# LIFO – Last In, First Out
# It means the element inserted last will be removed first.

# Think about a stack of plates:
# For example, we insert:
# stack = []
# stack.append(10)
# stack.append(20)
# stack.append(30)

# 2. Three important operations
# Operation	 Meaning
# Push	     Insert an element
# Pop	         Remove the top element
# Peek	     View the top element without removing it

# C. Peek
# View the top element without removing it.
# stack = [10, 20, 30]
# print(stack[-1])
# Output:
# 30

# Notice: the stack remains [10, 20, 30].

# Important: We check whether the stack is empty before pop() or peek(). This avoids errors.
# Time complexity
# Operation	Time complexity
# Push	    O(1) amortized
# Pop	        O(1)
# Peek	    O(1)

# Python list push is O(1) amortized; occasional resizing can take O(n).

# 5. List vs Linked List – Important interview difference
# Feature	List	Linked List
# Storage	Dynamic array	Nodes
# Push	append()	Create node
# Pop	pop()	Move head
# Peek	stack[-1]	head.data
# Extra memory	Less overhead	Extra pointer per node

# Interview question: Why do we insert and delete at the head in Linked List Stack?

# Answer: Because inserting and deleting at the head takes O(1) time. If we use the tail of a singly linked list, deleting the last node requires traversing the list, which takes O(n).