

# Section 1 – Easy (Q1–Q5)
# Q1. What is DSA? Explain the difference between Data Structures and Algorithms with  real-world example.
# Q2. What are the four main built-in data structures in Python? Explain one use case for each.
# Q5. What is Big O Notation? Why do developers use it when analyzing algorithms?



# 1. What is an array? Explain how a Python list works as a dynamic array.
# 2. Which are the main list operations? Explain the difference between append(), insert(), remove(), and pop() with examples.
# 3.1. What is the time complexity of list numbers[3]?
# O(1) why?
# 4. Slicing: What will be the output?
#    numbers = [10, 20, 30, 40, 50, 60]
#    print(numbers[1:4])
#    print(numbers[:3])
#    print(numbers[::2])
#    print(numbers[::-1])
# 5. Copying: What is the difference between list.copy() and list[:]? Are they deep copies or shallow copies?
# import copy

# a = [1, [2, 3]]

# shallow = copy.copy(a)
# deep = copy.deepcopy(a)

# a[1][0] = 99

# print(a)         # [1, [99, 3]]
# print(shallow)   # [1, [99, 3]]  <- changed too
# print(deep)      # [1, [2, 3]]   <- not changed

# Section 2 – Medium (Q6–Q10)


# Q6. Explain the difference between Time Complexity and Space Complexity with a Python example.
# Q7. What is the time complexity of the following code? Explain your answer.
# numbers = [10, 20, 30, 40, 50] for num in numbers:    print(num)

# Q8. What is the difference between O(1), O(log n), O(n), and O(n²)? Give one practical example for each.
# Q9. What is the difference between algorithmic optimization and Pythonic optimization? Explain with examples.
# Q10. Compare list.append(x) and list.insert(0, x). What are their time complexities, and why?



# Section 3 – Hard (Q11–Q15)

# Q11. Analyze the time complexity of the following code:
# def calculate(n):
#     for i in range(n):        
#         print(i)    
#         for j in range(n):        
#             for k in range(n):            
#                 print(j, k)



# Explain how you arrive at the final Big O complexity.

# Q12. What is the time and space complexity of this function?
# def process(numbers):    
#     result = []    
#     for num in numbers:        
#         result.append(num * 2)    
#         return result



# Explain why.

# Q13. You have a list containing 1 million elements. You need to find a particular element.
# Compare Linear Search and Binary Search. Which would you choose and why? What condition must be satisfied to use Binary Search?



# Q15. Consider the following two approaches for checking duplicates.

# Approach A:
# def check_duplicates(numbers):    for i in range(len(numbers)):        for j in range(i + 1, len(numbers)):            if numbers[i] == numbers[j]:                return True    return False



# Approach B:
# def check_duplicates(numbers):    return len(numbers) != len(set(numbers))



# Answer the following:
# 1. What is the time complexity of Approach A?
# 2. What is the average-case time complexity of Approach B?
# 3. Which approach is more efficient for large inputs?
# 4. What is the space complexity of both approaches?
# 5. Explain why using a set improves performance.