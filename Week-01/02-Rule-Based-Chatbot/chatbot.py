
# =====================================================
# WEINTERN AI ENGINEERING INTERNSHIP
# TASK 2: RULE-BASED CHATBOT
# Developer: Tejas Vinayak Mahajan
# Technologies: Python, Regex, NLP Basics
# =====================================================


# 1. IMPORT REQUIRED LIBRARIES

import re
import random


# =====================================================
# 2. TEXT PREPROCESSING
# =====================================================

def clean_text(text):

    # Convert text into lowercase
    text = text.lower()

    # Remove punctuation and special characters
    text = re.sub(r"[^a-z0-9\s]", "", text)

    # Replace multiple spaces with a single space
    text = re.sub(r"\s+", " ", text)

    # Remove extra spaces from beginning and end
    text = text.strip()

    return text


# =====================================================
# 3. INTENT KEYWORD MAPPING
# =====================================================

intents = {

    "goodbye": [
        "bye",
        "goodbye",
        "see you",
        "exit",
        "quit"
    ],

    "greeting": [
        "hello",
        "hi",
        "hey",
        "good morning",
        "good evening",
        "good night"
    ],

    "python": [
        "python",
        "programming",
        "programming language",
        "python language",
        "coding"
    ],

    "ai_ml": [
        "artificial intelligence",
        "machine learning",
        "deep learning",
        "ai",
        "ml"
    ],

    "projects": [
        "project",
        "projects",
        "internship",
        "internships",
        "portfolio",
        "portfolio website"
    ],

    "thanks": [
        "thank you",
        "thanks"
    ]

}


# =====================================================
# 4. RESPONSE MAPPING
# =====================================================

responses = {

    "greeting": [
        "Hello! How can I help you today?",
        "Hi there! Nice to meet you.",
        "Hey! What would you like to know?"
    ],

    "python": [
        "Python is a beginner-friendly programming language used in AI, Machine Learning, automation and web development.",

        "Python is popular because of its simple syntax and powerful libraries.",

        "Python is widely used for programming, data science and Artificial Intelligence."
    ],

    "ai_ml": [
        "Artificial Intelligence enables machines to perform tasks that normally require human intelligence.",

        #"Machine Learning is a subset of AI that allows computers to learn patterns from data.",

        #"Deep Learning is a subset of Machine Learning based on artificial neural networks."
    ],

    "projects": [
        "Working on projects is a great way to improve your programming skills. Start with small projects and gradually increase complexity.",

        "An internship helps you gain practical experience and apply your technical knowledge.",

        "You can build projects in Python, Machine Learning, Web Development and Artificial Intelligence."
    ],

    "thanks": [
        "You're welcome! Happy to help.",
        "My pleasure!",
        "Glad I could help!"
    ],

    "goodbye": [
        "Goodbye! Have a great day.",
        "See you again! Keep learning.",
        "Bye! Best wishes for your projects."
    ],

    "fallback": [
        "Sorry, I didn't understand that. Could you rephrase?",

        "I'm still learning. Please try asking something else.",

        "I don't have an answer for that yet. Can you ask differently?"
    ]

}


# =====================================================
# 5. INTENT RECOGNITION
# =====================================================

def detect_intent(user_input):

    # Check each intent and its associated keywords
    for intent, keywords in intents.items():

        # Check each keyword
        for keyword in keywords:

            # Create a regular expression pattern
            pattern = r"\b" + re.escape(keyword) + r"\b"

            # Search for the keyword in the user message
            if re.search(pattern, user_input):

                return intent

    # Return fallback if no keyword is found
    return "fallback"


# =====================================================
# 6. RESPONSE GENERATION
# =====================================================

def get_response(intent):

    # Check if the detected intent exists
    if intent in responses:

        # Select a random response
        return random.choice(responses[intent])

    else:

        # Return fallback response
        return random.choice(responses["fallback"])


# =====================================================
# 7. MAIN CHATBOT FUNCTION
# =====================================================

def chatbot():

    print("\n" + "=" * 50)
    print("          TEJAS RULE-BASED CHATBOT")
    print("=" * 50)

    print("\nBot: Hello! Welcome to my chatbot.")
    print("Bot: I can answer questions about:")
    print("     1. Python")
    print("     2. Artificial Intelligence and Machine Learning")
    print("     3. Projects and Internships")
    print("\nBot: Type 'bye' to exit.")

    # Continue conversation until the user exits
    while True:

        # Accept user input
        user_input = input("\nYou: ")

        # Preprocess the input
        cleaned_message = clean_text(user_input)

        # Handle empty messages
        if not cleaned_message:

            print("Bot: Please enter a message.")
            continue

        # Identify the user's intent
        intent = detect_intent(cleaned_message)

        # Generate an appropriate response
        response = get_response(intent)

        # Display chatbot response
        print("\nBot:", response)

        # Exit when goodbye intent is detected
        if intent == "goodbye":

            print("\nBot: Thank you for chatting!")
            break


# =====================================================
# 8. PROGRAM EXECUTION
# =====================================================

if __name__ == "__main__":

    chatbot()


# =====================================================
# END OF PROJECT
# =====================================================


