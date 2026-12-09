# ✅ Day 4: Database, SQLAlchemy & ORM ↔ Schema Mapping
# 🔹 1. Big Picture (Before Code)
# FastAPI does NOT include an ORM like Django.
# So we use SQLAlchemy.

# Data Flow (IMPORTANT)
# Request
#   ↓
# Pydantic (Request Schema)
#   ↓
# SQLAlchemy Model (DB)
#   ↓
# SQLAlchemy Object
#   ↓
# Pydantic (Response Schema)
#   ↓
# JSON Response


# 👉 The bridge between ORM and schema = from_attributes

# 🔹 2. SQLAlchemy vs Django ORM (Mental Mapping)
# Django	FastAPI
# models.py	SQLAlchemy models
# Model.objects.all()	db.query(Model).all()
# save()	db.add() + db.commit()
# serializers	Pydantic schemas
# ModelSerializer	from_attributes=True


# 🔹 3. Database Setup (Core Boilerplate)
# database.py
# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker, declarative_base

# DATABASE_URL = "sqlite:///./test.db"

# engine = create_engine(
#     DATABASE_URL, connect_args={"check_same_thread": False}
# )

# SessionLocal = sessionmaker(
#     autocommit=False, autoflush=False, bind=engine
# )

# Base = declarative_base()


# 👉 This is equivalent to Django DB settings + connection pool

# 🔹 4. DB Session Dependency (MOST IMPORTANT)
# Why?
# One DB session per request
# Auto close after response

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()


# 🔥 This is why you learned Depends yesterday

# 🔹 5. SQLAlchemy Model (DB Table)
# models.py
# from sqlalchemy import Column, Integer, String
# from database import Base

# class User(Base):
#     __tablename__ = "users"

#     id = Column(Integer, primary_key=True, index=True)
#     name = Column(String, index=True)
#     email = Column(String, unique=True, index=True)


# Equivalent to:
# class User(models.Model):
#     ...

# 🔹 6. Create Tables
# Base.metadata.create_all(bind=engine)
# Equivalent to:
# python manage.py migrate

# 🔹 7. Pydantic Schemas (IMPORTANT SEPARATION)
# Request schema
# class UserCreate(BaseModel):
#     name: str
#     email: str

# Response schema
# from pydantic import BaseModel, ConfigDict

# class UserResponse(BaseModel):
#     id: int
#     name: str
#     email: str

#     model_config = ConfigDict(from_attributes=True)
# 🔥 from_attributes=True = ORM → Schema conversion

# 🔹 8. Why from_attributes is REQUIRED (You asked this!)

# Without it ❌:
# return db_user
# → ValidationError
# With it ✅:
# return db_user
# FastAPI reads:

# db_user.id
# db_user.name

# 🔹 9. Create User (POST)
# @app.post("/users", response_model=UserResponse)
# def create_user(
#     user: UserCreate,
#     db: Session = Depends(get_db)
# ):
#     db_user = User(name=user.name, email=user.email)
#     db.add(db_user)
#     db.commit()
#     db.refresh(db_user)
#     return db_user

# Django equivalent:
# User.objects.create(...)

# 🔹 10. Read Users (GET)
# @app.get("/users", response_model=list[UserResponse])
# def get_users(db: Session = Depends(get_db)):
#     return db.query(User).all()
# 🔥 Returning ORM objects directly — thanks to from_attributes.

# 🔹 11. Common Day-4 Mistakes (VERY IMPORTANT)

# ❌ Returning ORM without from_attributes
# ❌ Using same schema for request & response
# ❌ Forgetting db.refresh()
# ❌ Not closing DB sessions
# ❌ Mixing DB logic in routers

# 🧪 Day 4 Tasks (Do This Carefully)
# 📝 Task 1

# Create User SQLAlchemy model
# Create tables

# 📝 Task 2

# Create:
# UserCreate schema
# UserResponse schema (with from_attributes=True)

# 📝 Task 3

# Implement:
# POST /users
# GET /users

# 🧠 Day 4 Core Idea (Memorize)
# SQLAlchemy handles persistence, Pydantic handles validation, FastAPI connects them.

# 🟢 After Day 4, You Can:
# Build real CRUD APIs
# Explain ORM ↔ schema mapping
# Replace DRF serializers confidently