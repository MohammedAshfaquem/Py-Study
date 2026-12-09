# 1. What is Swagger?
# - Swagger provides interactive API documentation.
# - We can view all API endpoints.
# - We can test APIs directly from the browser.
# - We can send GET, POST, PUT, DELETE requests.

# 2. What is Redoc?
# - Redoc is another tool for displaying API documentation.
# - Provides clean and organized documentation.
# - Mainly used for reading and understanding APIs.
# - Does not provide the same built-in interactive API testing experience as Swagger UI.



# 5. How to implement drf-yasg?
# Step 1: Install package
# pip install drf-yasg

# Step 2: Add to INSTALLED_APPS
# INSTALLED_APPS = 
#     [    ...,
#      'rest_framework',
#      'drf_yasg',
#     ]



# Step 3: Configure URLs in urls.py
# from django.urls import path, re_pathfrom rest_framework 
# import permissionsfrom drf_yasg.views 
# import get_schema_viewfrom drf_yasg 
# import openapischema_view = get_schema_view(    openapi.Info(        title="Student API",        default_version='v1',        description="Student API Documentation",    ),    public=True,    permission_classes=[permissions.AllowAny],)urlpatterns = [    path('swagger/', schema_view.with_ui('swagger',         cache_timeout=0), name='schema-swagger-ui'),    path('redoc/', schema_view.with_ui('redoc',         cache_timeout=0), name='schema-redoc'),]



# Step 4: Run the server
# python manage.py runserver


# 6. Access documentation
# Swagger UI
# Interactive

# http://127.0.0.1:8000/swagger/
#  Copy URL
# Redoc

# http://127.0.0.1:8000/redoc/
#  Copy URL
# 7. Main Differences
# Feature	Swagger UI	Redoc
# View API endpoints	Yes	Yes
# Test APIs	Yes	No built-in interactive testing
# Display request/response	Yes	Yes
# Documentation style	Interactive	Clean and organized
# Main purpose	Test and explore APIs	Read API documentation