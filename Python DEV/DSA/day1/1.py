# 1. What is DSA?
# DSA stands for:-Data Structures Algorithms
# A data structure is a way of organizing and storing data so that we can access, manage, and modify it efficiently.

# Imagine you are developing an e-commerce application.
# You need to store:
# - Customer information
# - Product details
# - Orders
# - Shopping cart items
# - Payment information
# How would you organize this information?
# You could use Python's data structures:
# # Listproducts = ["Laptop", "Mobile", "Keyboard"]# Tuplecoordinates = (10, 20)# Dictionaryuser = {    "name": "Ashfaque",    "age": 25,    "role": "Developer"}# Setcategories = {"Electronics", "Clothing", "Books"}
# Each data structure organizes information differently.
# Important: Choosing the right data structure can make your application faster and easier to maintain.


# 1.2 What is an Algorithm?
# An algorithm is a step-by-step procedure for solving a particular problem.
# For example, suppose you have this list:
# numbers = [10, 40, 20, 80, 30]
# Your task is to find the largest number.
# How would you solve it?

# Steps:
# 1. Assume the first number is the maximum.
# 2. Compare it with the next number.
# 3. If the next number is larger, update the maximum.
# 4. Continue until the list ends.
# 5. Return the maximum number.
# Python implementation:
# def find_max(numbers):    
#   maximum = numbers[0]    
#   for num in numbers:        
#       if num > maximum:            
#       maximum = num    
#       return maximumprint(find_max([10, 40, 20, 80, 30]))
# Output:
# 80


# This step-by-step approach is an algorithm.
# 1.3 Difference between Data Structure and Algorithm
# Data Structure	Algorithm
# Organizes data	Solves a problem
# Defines           how data is stored	Defines how operations are performed
# Example:          List	        Example: Searching
# Example:          Dictionary	    Example: Sorting

# Think of it this way:
# - Data Structure = How you organize your books on a shelf.
# - Algorithm      = How you find a particular book on that shelf.


# 1.4 Why is DSA important?
# Consider two developers building the same application.
# Developer A writes code that works but doesn't consider efficiency.
# Developer B writes code that works and also considers efficiency.
# Suppose both developers need to find a username in a collection of 1 million users.
# A poorly designed solution might compare the username against every user.
# A better solution might use a dictionary for efficient lookups.
# The difference becomes significant as data grows.

# DSA helps developers:
# - Write efficient code.
# - Reduce execution time.
# - Reduce unnecessary memory usage.
# - Handle large amounts of data.
# - Solve complex problems.
# - Prepare for technical interviews.