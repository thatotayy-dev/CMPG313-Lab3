def get_llm_response(user_input: str) -> str:
    responses = {
        "hello": "Hello! How can I assist you today?",
        "i feel stressed": "I understand. Stress can be difficult. Have you tried relaxing activities?",
        "i am tired": "Rest is important. Make sure you get enough sleep.",
        "i need more sleep": "Sleep is essential for good health. Try to maintain a regular sleep schedule.",
        "my mother is strict": "Family relationships can be complex. Have you talked to her about how you feel?",
    }
    return responses.get(user_input.lower(), "That's interesting. Can you tell me more about that?")

if __name__ == "__main__":
    print("Modern AI Chatbot")
    print("Type 'quit' to stop.\n")
    while True:
        user = input("You: ")
        if user.lower() == "quit":
            print("Bot: Goodbye!")
            break
        print("Bot:", get_llm_response(user))