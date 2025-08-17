# Simple Rule-Based Chatbot using if-else

def chatbot():
    print("Hello! I am ChatBot. Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ").lower()

        if user_input == "hi" or user_input == "hello":
            print("Bot: Hello! How can I help you?")
        
        elif "your name" in user_input:
            print("Bot: I am a simple chatbot created in Python.")
        
        elif "how are you" in user_input:
            print("Bot: I’m doing great! Thanks for asking.")
        
        elif "time" in user_input:
            from datetime import datetime
            print("Bot: Current time is", datetime.now().strftime("%H:%M:%S"))
        
        elif "bye" in user_input:
            print("Bot: Goodbye! Have a great day!")
            break
        
        else:
            print("Bot: Sorry, I didn’t understand that.")

# Run chatbot
if __name__ == "__main__":
    chatbot()
