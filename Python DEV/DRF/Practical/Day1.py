# STEP 1:
# pip install django djangorestframework
# django-admin startproject book_project
# cd book_project
# python manage.py startapp books

# INSTALLED_APPS = [
#     'rest_framework',
#     'books',
# ]

# STEP 2:
# from django.db import models


# class Book(models.Model):
#     title = models.CharField(max_length=200)
#     price = models.IntegerField()
#     def __str__(self):
#         return self.title
    
    
# python manage.py makemigrations
# python manage.py migrate
# python manage.py runserver


# from rest_framework import serializers
# from .models import Book


# class BookSerializer(serializers.ModelSerializer):

#     class Meta:
#         model = Book
#         fields = '__all__'
        
# STEP 3:
# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework import status

# from .models import Book
# from .serializers import BookSerializer


# class BookAPIView(APIView):

#     # GET - Get all books
#     def get(self, request):
#         books = Book.objects.all()
#         serializer = BookSerializer(books, many=True)
#         return Response(
#             serializer.data,
#             status=status.HTTP_200_OK
#         )

#     # POST - Create a new book
#     def post(self, request):
#         serializer = BookSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(
#                 serializer.data,
#                 status=status.HTTP_201_CREATED
#             )
#         return Response(
#             serializer.errors,
#             status=status.HTTP_400_BAD_REQUEST
#         )
        
# STEP 4:
    
# from django.urls import path
# from .views import BookAPIView


# urlpatterns = [
#     path('books/', BookAPIView.as_view(), name='book-list'),
# ]

# from django.contrib import admin
# from django.urls import path, include


# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('api/', include('books.urls')),
# ]