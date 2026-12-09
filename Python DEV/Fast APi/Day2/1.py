# 🎯 Day 2 Objective

# By end of Day 2, you will:

# Understand Request Body

# Use Pydantic models

# Know how FastAPI decides body vs query

# Validate input automatically

# Compare Pydantic with DRF serializers clearly

# 🔹 1. Where Does Data Come From? (CORE CONCEPT)

# FastAPI decides data source using function parameters.

# Parameter Type	Source
# Path param	URL path
# Simple type (int, str)	Query
# Pydantic model	Request body
# Header()	Headers
# Cookie()	Cookies
# 🔥 Example
# @app.post("/users/{user_id}")
# def create_user(
#     user_id: int,          # PATH
#     active: bool = True,   # QUERY
#     user: UserCreate       # BODY
# ):


# FastAPI knows without configuration.

# 🔹 2. What is Request Body?

# Definition:
# Request body is JSON data sent by the client (mostly in POST/PUT).

# Example:

# {
#   "name": "Ashfaque",
#   "age": 25
# }


# FastAPI:

# Parses JSON

# Validates it

# Converts it to Python object

# 🔹 3. Why Pydantic? (DRF Serializer Replacement)
# Django REST Framework
# class UserSerializer(serializers.Serializer):
#     name = serializers.CharField()
#     age = serializers.IntegerField()

# FastAPI
# class UserCreate(BaseModel):
#     name: str
#     age: int


# Same purpose, less code.

# 🔹 4. Creating First Pydantic Model
# from pydantic import BaseModel

# class UserCreate(BaseModel):
#     name: str
#     age: int


# Rules:

# Inherits from BaseModel

# Fields use type hints

# Required unless default is given

# 🔹 5. Using Request Body in API
# @app.post("/users")
# def create_user(user: UserCreate):
#     return user


# Key:

# user is automatically read from request body

# No request.POST

# No manual JSON parsing

# 🔹 6. Required vs Optional Fields
# Required
# class UserCreate(BaseModel):
#     name: str
#     age: int

# Optional
# from typing import Optional

# class UserCreate(BaseModel):
#     name: str
#     age: Optional[int] = None

# 🔹 7. Validation in Action

# Send wrong data:

# {
#   "name": "Ashfaque",
#   "age": "twenty"
# }


# Response:

# 422 Unprocessable Entity


# FastAPI handles:

# Missing fields

# Wrong types

# Invalid JSON

# 🔹 8. Response Model (VERY IMPORTANT)

# Controls what API returns.

# @app.post("/users", response_model=UserCreate)
# def create_user(user: UserCreate):
#     return user


# Benefits:

# Hide sensitive fields

# Clean responses

# Better docs

# 🔹 9. Django Mental Mapping
# Django DRF	FastAPI
# Serializer	Pydantic
# request.data	Function param
# is_valid()	Auto
# serializer.errors	Auto