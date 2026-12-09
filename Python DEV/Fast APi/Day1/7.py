# from importlib.resources import path


# 🔹 7. Path Operations (Routing Deeply Explained)
# ❓ What is a Path Operation?
# A function mapped to:
# A URL path
# An HTTP method

# @app.get("/users")
# def get_users():
#     return ["A", "B"]


# Decorator defines:
# HTTP method
# URL path

# Function defines:
# Logic
# Response

# 🔹 8. Path Parameters (Deep)
# @app.get("/users/{user_id}")
# def get_user(user_id: int):
#     return {"user_id": user_id}


# Key points:
# {user_id} → dynamic
# int → validation
# Wrong type → 422 error

# 🔹 9. Query Parameters (Deep)
# @app.get("/search")
# def search(name: str, limit: int = 10):
#     return {"name": name, "limit": limit}


# Rules
# Default value → optional param
# No default → required param