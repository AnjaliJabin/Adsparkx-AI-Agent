def generate_response(query, context, persona):

    if persona == "Technical Expert":
        return f"""
Question: {query}

Based on the documentation:

{context}

Explanation:
The issue appears related to the requested topic.
Review the documentation above for technical details.
"""

    elif persona == "Frustrated User":
        return f"""
I understand this issue can be frustrating.

Here's some information that may help:

{context}

If the problem continues, please contact support.
"""

    elif persona == "Beginner":
        return f"""
No worries! Here's a simple explanation.

{context}

Follow the steps carefully and you should be able to solve the issue.
"""

    else:
        return f"""
Answer:

{context}
"""