# 🔹 2. ASGI – The Backbone of FastAPI
# ❓ What is ASGI?
# ASGI (Asynchronous Server Gateway Interface) allows Python apps to:

# Handle many requests at once
# Support async I/O
# Handle WebSockets

# ⚙️ ASGI vs WSGI
# WSGI	ASGI
# Sync	Async
# One request per worker	Concurrent requests
# Django default	FastAPI native

# Example mental model:

# WSGI:

# Request 1 → wait → response
# Request 2 → wait → response


# ASGI:

# Request 1 → waiting (DB)
# Request 2 → processing
# Request 3 → processing


# This is why FastAPI is fast.