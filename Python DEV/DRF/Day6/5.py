# 📈 Building Scalable APIs
# 👉 Useful for: handling high traffic and making APIs faster, reliable, and efficient.

# 🔑 Key Points
# Caching 🗂️
# Stores frequently used data (e.g., popular API responses) in memory.
# Reduces database hits → faster responses.
# Example: use Redis or Django’s cache framework.

# Throttling ⏳
# Limits how many requests a user/client can make in a time period.
# Prevents abuse, spam, or DDoS attacks.
# Example: UserRateThrottle in DRF.

# Batching 📦
# Instead of multiple API calls, group them into one request.
# Saves network overhead and improves performance.
# Example: fetch multiple resources in a single API call.