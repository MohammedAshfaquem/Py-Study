# Python Lists as Dynamic Arrays:
# A Python list is a dynamic array that can automatically grow or shrink when elements are added or removed.



# What is the time complexity of accessing an element by index?

# O(1), because Python can directly access the element using its index.\
    
    
# What is the time complexity of append()?
# O(1) amortized. Occasionally, Python needs to allocate a larger memory area and copy existing references, which takes O(n).

# Why is inserting an element at the beginning O(n)?
# Because existing elements need to shift to make space for the new element.