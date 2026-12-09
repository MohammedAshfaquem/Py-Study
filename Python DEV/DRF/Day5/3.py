# 🔑 Title: Third-party Auth (OAuth2, JWT)
# Sometimes, instead of handling usernames/passwords ourselves, we can :

# 1️⃣ JWT Authentication (JSON Web Token)
# tokens for secure stateless login.
# After login → server returns a JWT (looks like xxxxx.yyyyy.zzzzz).
# Client must send this token with each request:
# no sessions needed.
# JWT has 3 parts: Header.Payload.Signature
# Header = type + algorithm
# Payload = user info (id, username, expiry)
# Signature = secure key to prevent tampering
# Token is self-contained → no DB lookup needed!
# Client sends JWT in header.
# Server only decodes & verifies signature.
# Authorization: Bearer <your_jwt_token>
# In DRF → it commonly done with django-rest-framework-simplejwt.


