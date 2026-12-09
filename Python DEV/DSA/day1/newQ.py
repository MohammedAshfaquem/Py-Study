# diff of space complexity and auxiliary space complexity


# Q: Both nested loops and set() use loops internally. Then why does nested loops take O(n²), while using set() takes O(n)?

# Answer:
# The difference is how many times we check each element.

# Approach 1: Nested loops – O(n²)
# for i in numbers:    for j in numbers:        if i == j:            pass



# - Outer loop runs n times.
# - Inner loop runs n times for every outer iteration.
# - Total operations: n × n = n².
# Approach 2: Using set – O(n)
# unique_numbers = set(numbers)



# - Set iterates through the input once.
# - Each element is checked using hashing.
# - Hash lookup takes O(1) on average.
# - Total operations: n × O(1) = O(n


# Q1. What happens to a list when a function finishes execution?
# def test(): 
#     numbers = [10, 20, 30]
    
# test()



# A. List always remains in heap memory.
# B. List immediately moves to stack memory.
# C. List can be garbage-collected if no references remain.
# D. List moves to cache memory.