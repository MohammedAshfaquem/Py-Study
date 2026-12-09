# 🔹 4. Pydantic – Validation Engine
# ❓ Why Pydantic?

# Because APIs deal with data, and data must be:
# Valid
# Typed
# Structured

# Pydantic:
# Reads type hints
# Validates input
# Converts data
# Produces errors

# Example:

# class User(BaseModel):
#     name: str
#     age: int


# Input:
# {"name": "Ashfaque", "age": "25"}


# Output:
# {"name": "Ashfaque", "age": 25}


# Conversion is automatic.