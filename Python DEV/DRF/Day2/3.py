# ViewSet & ModelViewSet

# 1. ViewSet
# - Provides actions to handle HTTP requests.
# # - You need to write your own logic for database operations.
# # - Does not automatically provide CRUD operations.


# from rest_framework.viewsets import ViewSet
# from rest_framework.response import Response

# class StudentViewSet(ViewSet):

#     def get_all(self, request):
#         students = Student.objects.all()
#         serializer = StudentSerializer(students, many=True)
#         return Response(serializer.data)

#     def create(self, request):
#         serializer = StudentSerializer(data=request.data)

#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)

#         return Response(serializer.errors)

# 2. ModelViewSet
# - Provides ready-made CRUD operations.
# - Automatically handles common database operations using a queryset and serializer.
# - Less code compared to ViewSet.

# from rest_framework.viewsets import ModelViewSet

# class StudentViewSet(ModelViewSet):
#     queryset = Student.objects.all()
#     serializer_class = StudentSerializer

# 3. Main Differences
# Feature	           ViewSet	ModelViewSet
# CRUD operations	   Manual	Built-in
# queryset required  No	    Usually yes
# serializer_class   No	    Yes
# Custom logic	   Yes	    Yes
# Code required	   More	    Less


# 4. ModelViewSet provides these 6 actions
# Action	HTTP Method	Purpose
# list	GET	Get all students
# retrieve	GET	Get one student
# create	POST	Create student
# update	PUT	Update entire student
# partial_update	PATCH	Update specific fields
# destroy	DELETE	Delete student