# GenericAPIView and Mixins

# 1. GenericAPIView
# - It is an advanced version of APIView.
# - Provides built-in support for working with querysets and serializers.
# - We don't need to manually fetch objects every time.
# - It provides methods like get_queryset() and get_object().

# from rest_framework.generics import GenericAPIView
# from rest_framework.response import Response
# class StudentAPIView(GenericAPIView):
#     queryset = Student.objects.all()
#     serializer_class = StudentSerializer
#     def get(self, request):
#         students = self.get_queryset()
#         serializer = self.get_serializer(students, many=True)
#         return Response(serializer.data)

# 2. Mixins – Reusable CRUD Logic
# Mixins are reusable classes that provide ready-made logic for common operations.

# DRF provides 5 important mixins.
# Mixin	              Purpose    	    HTTP Method
# ListModelMixin	  Get all records	GET
# RetrieveModelMixin  Get one record	GET
# CreateModelMixin	  Create a record	POST
# UpdateModelMixin	  Update a record	PUT/PATCH
# DestroyModelMixin	  Delete a record	DELETE


# 3. Difference between APIView, GenericAPIView and Mixins
# Feature	            APIView	                    GenericAPIView	    Mixins
# HTTP methods	        Yes	                        Yes	                No, provide reusable actions
# Queryset support	    No built-in generic support	Yes	                Uses GenericAPIView
# Serializer support	Manual	                    Built-in helpers	Uses GenericAPIView
# CRUD logic	        Manual	                    Not automatic	    Reusable CRUD logic