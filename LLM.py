from transformers import pipeline

print("Loading model... please wait")

chatbot = pipeline(
    "text-generation",
    model="google/flan-t5-small"
)

print("Model loaded successfully!\n")

def get_llm_response(user_input: str) -> str:
    response = chatbot(
        user_input,
        max_new_tokens=60
    )
    
    return response[0]["generated_text"]


if __name__ == "__main__":
    print("Modern AI Chatbot")
    print("Type 'quit' to stop.\n")

    while True:
        user = input("You: ")

        if user.lower() == "quit":
            print("Bot: Goodbye!")
            break

        print("Bot: Thinking...")
        reply = get_llm_response(user)
        print("Bot:", reply)