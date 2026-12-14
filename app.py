
def helpdesk_agent(question):
    question = question.lower()

    if "leave" in question:
        return "Please contact HR for leave-related support."

    elif "wifi" in question:
        return "Please check your Wi-Fi connection."

    elif "password" in question:
        return "Please contact IT support for password assistance."

    else:
        return "Please contact HR or IT support for help."


print("Welcome to HR-IT Helpdesk Agent!")
