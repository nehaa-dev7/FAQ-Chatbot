# Simple FAQ Chatbot

print("========== FAQ CHATBOT ==========")
print("Bot: Hello! Welcome to FAQ Bot.")
print("Bot: Ask me anything. Type 'bye' to exit.")

# Predefined questions and answers
faq = {
    "hi": "Hello! How can I help you?",
    "hello": "Hi there! How can I help you?",
    "what is python": "Python is a high-level programming language.",
    "who created python": "Python was created by Guido van Rossum.",
    "what is html": "HTML stands for HyperText Markup Language.",
    "what is css": "CSS stands for Cascading Style Sheets.",
    "what is javascript": "JavaScript is a programming language used to make websites interactive.",
    "what is chatbot": "A chatbot is a software application that communicates with users through text or voice.",
    "thank you": "You're welcome!"
}

# Chatbot conversation
while True:

    user_input = input("\nYou: ").lower().strip()

    if user_input == "bye":
        print("Bot: Goodbye! Have a great day!")
        break

    elif user_input in faq:
        print("Bot:", faq[user_input])

    else:
        print("Bot: Sorry, I don't know the answer to that question.")
        print("Bot: Please try asking something else.")