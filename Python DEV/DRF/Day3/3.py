# ✅ Custom Permission

# Sometimes you need rules like “Only authors can edit their own posts”.
# You can create your own permission class.'
# In Django REST Framework (DRF), BasePermission provides 2 main methods that you commonly override:
# 1. has_permission(self, request, view) – Checks request-level permission.
# 2. has_object_permission(self, request, view, obj) – Checks object-level permission.

# 1. has_permission(self, request, view)
# Checks request-level permission before accessing the view.
# Example: Only authenticated users can access the API.

# from rest_framework.permissions import BasePermission
# class IsAuthenticatedUser(BasePermission):
#     def has_permission(self, request, view):
#         return request.user.is_authenticated
# from rest_framework.permissions import BasePermission

# 2. has_object_permission(self, request, view, obj)
# Checks object-level permission for a particular object.
# Example: Only the author can edit their own post.

# class IsAuthor(BasePermission):
#     def has_object_permission(self, request, view, obj):
#         return obj.author == request.user


# class PostDetailView(APIView):
#     permission_classes = [IsAuthor]