# Week 1: FastAPI
# ✅ Day 1: FastAPI Basics & Project Setup
# 🔹 1. What is FastAPI?

# Definition:
# FastAPI is a modern, high-performance Python web framework used to build APIs quickly with automatic validation and documentation.

# ✅ Based on ASGI (Asynchronous Server Gateway Interface)
# ✅ Uses Python type hints
# ✅ Ideal for REST APIs and microservices

# 🔹 2. Key Features of FastAPI

# Extremely fast (built on Starlette)

# Automatic request validation

# Automatic API documentation (Swagger & ReDoc)

# Async support (async/await)

# Dependency Injection system

# Easy to scale & maintain

# 🔹 3. FastAPI Project Setup

# Create virtual environment:

# python -m venv env


# Activate environment:

# source env/bin/activate
# # or
# env\Scripts\activate


# Install FastAPI & Uvicorn:

# pip install fastapi uvicorn


# Create project file:

# main.py


# Run server:

# uvicorn main:app --reload

# 🔹 4. FastAPI Architecture (Concept)

# FastAPI internally uses:

# Starlette → Routing, middleware, requests, responses

# Pydantic → Data validation & serialization

# Django → Full-stack framework
# FastAPI → API-first framework

# 🔹 5. Basic FastAPI Concepts

# Application instance (FastAPI())

# Path operations (@app.get, @app.post)

# Path parameters

# Query parameters

# Automatic JSON response

# 🔹 6. First FastAPI Endpoint
# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/")
# def root():
#     return {"message": "Hello FastAPI"}

# 🔹 7. Swagger & ReDoc

# FastAPI provides automatic API docs:

# Swagger UI:

# http://127.0.0.1:8000/docs


# ReDoc UI:

# http://127.0.0.1:8000/redoc

# ✅ Day 2: Path Params, Query Params & Request Handling
# 🔹 1. Path Parameters

# Definition:
# Values passed directly in the URL path.

# @app.get("/users/{user_id}")
# def get_user(user_id: int):
#     return {"user_id": user_id}

# 🔹 2. Query Parameters

# Definition:
# Optional values passed after ? in the URL.

# @app.get("/search")
# def search(name: str, limit: int = 10):
#     return {"name": name, "limit": limit}

# 🔹 3. Type Validation

# FastAPI automatically:

# Converts types

# Throws validation errors

# Example error:

# 422 Unprocessable Entity

# 🔹 4. HTTP Methods

# GET → Fetch data

# POST → Create data

# PUT → Update data

# DELETE → Delete data

# ✅ Day 3: Pydantic Models (Like DRF Serializers)
# 🔹 1. What is Pydantic?

# Definition:
# Pydantic is used for data validation and serialization using Python type hints.

# 🔹 2. Request Body using Pydantic
# from pydantic import BaseModel

# class UserCreate(BaseModel):
#     name: str
#     age: int

# @app.post("/users")
# def create_user(user: UserCreate):
#     return user

# 🔹 3. Response Models
# @app.post("/users", response_model=UserCreate)
# def create_user(user: UserCreate):
#     return user

# 🔹 4. Validation Errors

# FastAPI automatically returns:

# Field errors

# Type mismatch

# Missing fields

# (No manual checks needed)

# ✅ Day 4: Dependency Injection & Database Basics
# 🔹 1. Dependency Injection

# Definition:
# A way to share logic (auth, db, pagination) across endpoints.

# from fastapi import Depends

# def common_dep():
#     return "Hello"

# @app.get("/test")
# def test(dep=Depends(common_dep)):
#     return dep

# 🔹 2. Database Setup (SQLAlchemy)

# Engine

# Session

# Base Model

# engine = create_engine(DB_URL)
# SessionLocal = sessionmaker(bind=engine)

# 🔹 3. Database Dependency
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# ✅ Day 5: Authentication, Middleware & Production Concepts
# 🔹 1. OAuth2 & JWT Authentication

# Password flow

# Access token

# Protected routes

# 🔹 2. Middleware

# Definition:
# Runs before and after each request.

# @app.middleware("http")
# async def log_request(request, call_next):
#     response = await call_next(request)
#     return response

# 🔹 3. Background Tasks
# from fastapi import BackgroundTasks

# 🔹 4. CORS & Environment Config

# CORSMiddleware

# .env files

# settings.py equivalent in FastAPI

# 🔹 5. ASGI vs WSGI

# WSGI → Django (sync)

# ASGI → FastAPI (async & concurrent)

# 🎯 Final Comparison (Django vs FastAPI)
# Django	FastAPI
# urls.py	Decorators
# views.py	Path functions
# DRF Serializers	Pydantic
# Middleware	Middleware
# WSGI	ASGI
# Full-stack	API-first