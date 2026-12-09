# 🔹 1. APIView
# Base class for building APIs.
# You write methods manually (get, post, put, delete).
# it Gives full control but more code.
# Method names must follow HTTP method names.
# You cannot use arbitrary names like get_all() as HTTP handlers.


# Example:

# from rest_framework.views import APIView
# from rest_framework.response import Response
# from .models import Post
# from .serializers import PostSerializer

# class PostAPIView(APIView):
#     def get(self, request):
#         posts = Post.objects.all()
#         serializer = PostSerializer(posts, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = PostSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors)


# 👉 Pros: Full control.
# 👉 Cons: More code (you write each method).


# APIView = Build from scratch (you choose every part).
