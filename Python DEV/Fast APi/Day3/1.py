# ✅ Day 3: Dependency Injection (Depends) & App Structure
# 🔹 1. What is Dependency Injection? (Concept First)
# ❓ The problem it solves

# Imagine this in every route:

# @app.get("/users")
# def get_users(q: str | None = None, page: int = 1):
#     ...


# Now repeat q, page, auth checks, DB session in 20 routes 😵

# ✅ Solution: Dependency Injection

# Dependency Injection = write logic once, reuse everywhere

# FastAPI will:

# Call the dependency

# Resolve its parameters

# Inject the return value into your route

# 🔹 2. Your First Depends() (Simple Example)
# from fastapi import Depends

# def common_params(q: str | None = None, page: int = 1):
#     return {"q": q, "page": page}

# @app.get("/items")
# def read_items(params: dict = Depends(common_params)):
#     return params

# 🧠 What happens internally?

# Request comes

# FastAPI sees Depends(common_params)

# Calls common_params(q, page)

# Injects return value into params

# No magic. Just controlled function calls.

# 🔹 3. Dependency vs Normal Function Call

# ❌ Normal call:

# params = common_params()


# ✔ Dependency call:

# params = Depends(common_params)


# Why?

# FastAPI controls lifecycle

# FastAPI validates inputs

# FastAPI documents it in Swagger

# 🔹 4. Why This Is Better Than Django (Important)
# Django way:

# Mix logic inside views

# Or write decorators

# Or middleware abuse

# FastAPI way:

# Explicit

# Composable

# Type-safe

# This is why FastAPI scales cleanly.

# 🔹 5. Dependency with Validation (Hidden Power)
# def pagination(
#     page: int = 1,
#     size: int = 10
# ):
#     return {"page": page, "size": size}

# @app.get("/products")
# def get_products(p: dict = Depends(pagination)):
#     return p


# 🔥 page & size:

# Are validated

# Appear in Swagger

# Are reusable

# 🔹 6. Dependencies Can Depend on Other Dependencies 😏
# def get_token(token: str):
#     return token

# def get_current_user(token: str = Depends(get_token)):
#     return {"user": "ashfaque"}

# @app.get("/profile")
# def profile(user=Depends(get_current_user)):
#     return user


# This is auth architecture in FastAPI.

# 🔹 7. Dependency Execution Order (Very Important)

# Order:

# Sub-dependencies

# Parent dependency

# Route function

# FastAPI builds a dependency tree.

# 🔹 8. Using Dependencies for Side Effects (Auth, Permissions)
# def verify_token(token: str):
#     if token != "secret":
#         raise HTTPException(status_code=401)

# @app.get("/secure")
# def secure_route(dep=Depends(verify_token)):
#     return {"msg": "Authorized"}


# Return value ignored — only validation matters.

# 🔹 9. APIRouter + Dependencies (Structure Begins)
# router = APIRouter(
#     prefix="/users",
#     dependencies=[Depends(verify_token)]
# )


# Every route inside is protected 🔒

# 🔹 10. Django Mental Mapping (Critical)
# Django	FastAPI
# Middleware	Dependencies
# Decorators	Dependencies
# CBV mixins	Dependencies
# request.user	Depends(get_current_user)