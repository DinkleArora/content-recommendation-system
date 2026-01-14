def chatbot_response(user_input):
    if "bored" in user_input.lower():
        return "Try a short comedy video!"
    elif "sad" in user_input.lower():
        return "Here is some uplifting content for you."
    else:
        return "I recommend something interesting for you."
