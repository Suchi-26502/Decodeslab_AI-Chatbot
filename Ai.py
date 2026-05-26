# Rule-Based AI Chatbot in Python

def chatbot():
    print("AI Chatbot: Hello! Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ").lower()

        # Rule-based responses
        if user_input in ["hello", "hi", "hey"]:
            print("Chatbot: Hello! How can I help you?")

        elif "your name" in user_input:
            print("Chatbot: I am a Rule-Based AI Chatbot.")

        elif "how are you" in user_input:
            print("Chatbot: I am fine and ready to help you!")

        elif "course" in user_input:
            print("Chatbot: I can help with Python, AI, DBMS, and IoT topics.")

        elif "python" in user_input:
            print("Chatbot: Python is a popular programming language used in AI and web development.")

        elif "time" in user_input:
            from datetime import datetime
            current_time = datetime.now().strftime("%H:%M:%S")
            print(f"Chatbot: Current time is {current_time}")

        elif user_input == "bye":
            print("Chatbot: Goodbye! Have a nice day.")
            break

        else:
            print("Chatbot: Sorry, I don't understand that.")

# Run the chatbot
chatbot()