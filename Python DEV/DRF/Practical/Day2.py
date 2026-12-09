# STEP 1: add another model and FK

# # models.py
# from django.db import models
# class Author(models.Model):
#     name = models.CharField(max_length=100)
#     def __str__(self):
#         return self.name


# class Book(models.Model):
#     title = models.CharField(max_length=200)
#     price = models.IntegerField()
#     author = models.ForeignKey(
#         Author,
#         on_delete=models.CASCADE,   # old Day 1 books have no author
#     )

#     def __str__(self):
#         return self.title


# python manage.py makemigrations
# python manage.py migrate


# # admin.py  (to create authors easily)
# from django.contrib import admin
# from .models import Author, Book

# admin.site.register(Author)
# admin.site.register(Book)


# STEP 2: create its nested serializer

# # serializers.py
# from rest_framework import serializers
# from .models import Author, Book


# class AuthorSerializer(serializers.ModelSerializer):

#     class Meta:
#         model = Author
#         fields = ['id', 'name', 'email']


# class BookSerializer(serializers.ModelSerializer):

#     author = AuthorSerializer(read_only=True)

#     class Meta:
#         model = Book
#         fields = ['id', 'title', 'price', 'author']


# STEP 3: on GET use built-in permission AllowAny

# # views.py
# from .models import Author, Book
# from .serializers import AuthorSerializer, BookSerializer


# class AuthorAPIView(APIView):


#     # GET - Get all authors
#     def get(self, request):
#         authors = Author.objects.all()
#         serializer = AuthorSerializer(authors, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)

#     # POST - Create a new author
#     def post(self, request):
#         serializer = AuthorSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)