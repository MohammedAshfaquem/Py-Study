# 1. What is URL Routing?
# URL routing means connecting a URL to a specific view function.
# When a user visits a URL, Django checks the URL pattern and decides which view should handle the request.


# 2. Static URLs
# A static URL is a URL that has a fixed path.
# The URL does not change based on user input.

# path('home/', views.home),


# 3. Dynamic URLs
# A dynamic URL contains a variable value that can change depending on the request.

# path('products/<int:id>/', views.product_detail),


# Common Django URL converters
# Converter	Meaning	              Example
# int	        Integer	              5
# str	        String                (excluding /)	ashfaque
# slug	    Slug                  (letters, numbers, hyphens, underscores)	python-course
# uuid	    UUID value	          550e8400-e29b...
# path	    String including /	  products/electronics



# 4. Named URLs (URL Names)
# Named URLs allow us to give a name to a URL pattern
# Instead of hardcoding URLs throughout our application, we can refer to them by name.

# path('products/', views.product_list, name='products'),

# 5. Passing Parameters to Views
# Passing parameters means sending values from the URL to a view function.
# For example, we want to display a particular user's profile.
