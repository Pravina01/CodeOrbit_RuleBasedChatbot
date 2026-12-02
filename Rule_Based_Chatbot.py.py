
import random

print("================================")
print("       MY PYTHON CHATBOT")
print("================================")
print("Hello! I am your chatbot.")
print("You can talk with me.")
print("Type 'bye' to exit.")

responses = {
    "hi": ["Hello! How are you?", "Hi! Nice to meet you!"],
    "hello": ["Hello! How can I help you?", "Hi there!"],
    "hey": ["Hey! How are you?"],
    "how are you": ["I am fine! Thank you.", "I am doing great!"],
    "your name": ["My name is Python Chatbot."],
    "who are you": ["I am a chatbot created using Python."],
    "help": ["Sure! How can I help you?"],
    "good morning": ["Good morning! Have a nice day!"],
    "good evening": ["Good evening!"],
    "thank": ["You're welcome!", "Happy to help you!"],
    "python": ["Python is a popular programming language."],
    "ai": ["AI means Artificial Intelligence."],
    "joke": ["Why did the computer go to the doctor? Because it had a virus!"],
    "love": ["That's wonderful! Love makes life beautiful."],
    "bye": ["Goodbye! Have a nice day!"]
}

while True:
    user = input("\nYou: ").lower().strip()

    if user in ["bye", "exit", "quit"]:
        print("Chatbot: Goodbye! See you again!")
        break

    answer_found = False

    for keyword, answers in responses.items():
        if keyword in user:
            print("Chatbot:", random.choice(answers))
            answer_found = True
            break

    if not answer_found:
        print("Chatbot: Sorry, I don't know that yet.")
        print("Chatbot: Please ask me another question.")
