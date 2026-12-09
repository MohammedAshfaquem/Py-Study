# Serialization & Deserialization in Django REST Framework (DRF)
# 1. Serialization
# - Serialization means converting Python objects into JSON format.
# - Used when sending data from the backend to the frontend.
# - Example: Converting a Django model object into JSON.


# 2. Deserialization
# - Deserialization means converting JSON data into Python data.
# - Used when receiving data from the frontend.
# - It also validates the incoming data before saving it to the database.


# 3. Simple Difference
# Serialization	         Deserialization
# Python → JSON	         JSON → Python
# Used to send data	     Used to receive data
# Model instance to JSON	 JSON to validated Python data
# Backend → Frontend	     Frontend → Backend