def detect_persona(user_message):

    text = user_message.lower()

    if any(word in text for word in
           ["error", "bug", "api", "server", "code"]):
        return "Technical Expert"

    elif any(word in text for word in
             ["angry", "frustrated", "upset", "not working"]):
        return "Frustrated User"

    else:
        return "Business Executive"