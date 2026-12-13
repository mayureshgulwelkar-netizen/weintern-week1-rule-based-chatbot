
import re
import random

# ----------------------------------py chatbot.py
# 1. Chatbot responses
# ----------------------------------

responses = {
    "greeting": [
        "Hello! How can I help you?",
        "Hi! Nice to meet you.",
        "Hey! How are you?"
    ],

    "programming": [
        
    ],

    "education": [
        "Learning every day improves your skills!",
        "Practice Python regularly to become better.",
        "Education is the key to knowledge and success."
    ],

    "goodbye": [
        "Goodbye! Have a great day!",
        "See you again!",
        "Thank you for chatting. Bye!"
    ]
}

# ----------------------------------
# 2. Keyword patterns
# ----------------------------------

patterns = {
    "greeting": r"\b(hello|hi|hey)\b",

    "programming": r"\b(python|java|programming|coding)\b",

    "education": r"\b(study|course|education|learning)\b",

    "goodbye": r"\b(bye|goodbye|exit|quit)\b"
}

# ----------------------------------
# 3. Identify user intent
# ----------------------------------

def recognize_intent(message):

    message = message.lower().strip()

    for intent, pattern in patterns.items():

        if re.search(pattern, message):
            return intent

    return "unknown"


# ----------------------------------
# 4. Generate chatbot response
# ----------------------------------

def chatbot_response(message):

    intent = recognize_intent(message)

    if intent == "unknown":
        return (
            "Sorry, I didn't understand. "
            "Try asking about Python, programming, "
            "education, or say hello."
        )

    return random.choice(responses[intent])


# ----------------------------------
# 5. Start chatbot
# ----------------------------------

def start_chatbot():

    print("=" * 45)
    print("       WELCOME TO MY CHATBOT")
    print("=" * 45)

    print("You can talk about:")
    print("1. Greetings")
    print("2. Programming")
    print("3. Education")
    print("4. Goodbye")

    print("\nType 'bye' to exit the chatbot.")
    print("-" * 45)

    while True:

        user_input = input("\nYou: ").strip()

        if user_input == "":
            print("Bot: Please enter something.")
            continue

        intent = recognize_intent(user_input)

        response = chatbot_response(user_input)

        print("Bot:", response)

        if intent == "goodbye":
            print("\nChatbot session ended.")
            break


# ----------------------------------
# 6. Run the chatbot
# ----------------------------------

if __name__ == "__main__":
    start_chatbot()
