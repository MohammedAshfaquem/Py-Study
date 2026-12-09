# FBV vs CBV in Django
# Django has two ways to create views:
# 1. FBV – Function-Based View
# 2. CBV – Class-Based View

# Both handle HTTP requests and return HTTP responses. The main difference is how we write and organize the views.
# 1. FBV (Function-Based View)
# FBV means writing a view using a normal Python function.




# Here:
# - def home() → Function.
# - request → Receives the HTTP request.
# - HttpResponse() → Returns a response.
# When to use FBV?
# - When the logic is simple.
# - When you need more control over the request.
# - When the view has custom conditions.
# - For small API endpoints.


# 2. CBV (Class-Based View)
# CBV means writing a view using a Python class.

# Here:
# - class HomeView → Class-based view.
# - get() → Handles GET requests.
# - post() → Handles POST requests.
# - as_view() → Converts the class into a callable view for URL routing.

# When to use CBV?
# - When you have multiple HTTP methods.
# - When you want to reuse common functionality.
# - When you need inheritance.
# - When you want to use Django's built-in generic views.


# 3. FBV vs CBV
# Feature	FBV	CBV
# Structure	Function	Class
# Syntax	def	class
# GET handling	if request.method == 'GET'	get()
# POST handling	if request.method == 'POST'	post()
# Reusability	Less built-in support	Supports inheritance
# Complexity	Simple	More structured

# 5. Which one should we use?
# Use FBV
# Simple and custom logic

# Example: Check user status, return a simple response, or perform a small operation.

# Use CBV
# Reusable and structured logic

# Example: Product CRUD, list views, detail views, and common operations.


# # 6. Interview-ready answer
# # "FBV stands for Function-Based View, where we write views using Python functions. 
# # CBV stands for Class-Based View, where we write views using Python classes. FBV is 
# # simple and easy to understand, whereas CBV supports inheritance,
# # reusability, and method-based request handling."

# Remember:
# - FBV → Function → def
# - CBV → Class → class
# - FBV → request.method
# - CBV → get(), post(), put(), delete()
# - CBV → as_view() in URL routing.