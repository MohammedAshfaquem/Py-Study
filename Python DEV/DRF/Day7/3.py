# Optimizing Queries in DRF – select_related() and prefetch_related()
# Both are used to reduce database queries and improve API performance.

# Suppose we have two models:

# class Author(models.Model):
#   name = models.CharField(max_length=100)
# 
# class Book(models.Model):    
#   title = models.CharField(max_length=100)
#   author = models.ForeignKey(Author, on_delete=models.CASCADE)

# 1. select_related()
# - Used for ForeignKey and OneToOne relationships.
# - Fetches related data using SQL JOIN.
# - Retrieves related objects in a single database query.

# 2. prefetch_related()
# - Used for ManyToMany and reverse ForeignKey relationships.
# - Executes separate database queries and combines the results in Python.
# - Avoids unnecessary repeated database queries.

# Feature	        select_related()	    prefetch_related()
# Relationship	    ForeignKey, OneToOne	ManyToMany, reverse ForeignKey
# SQL	            JOIN	                Separate queries
# Combining	         Database	            Python
# Purpose	        Reduce queries	        Reduce queries