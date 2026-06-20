from src.response_generator import generate_response

query = "I am unable to authenticate my API."

context = """
API Authentication

Authentication failures may occur due to:
- Invalid API key
- Expired token
- Missing authorization header

Verify credentials and regenerate keys if needed.
"""

response = generate_response(
    query,
    context,
    "Technical Expert"
)

print(response)