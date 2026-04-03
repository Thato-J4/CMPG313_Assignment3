import re
import random

rules = [
    (r'hello', ['Hello! How can I help you today?', 'Hi there!']),
    (r'my name is (.*)', ['Nice to meet you, %1', 'Hello %1, how are you today?']),
    (r'i feel (.*)', ['Why do you feel %1?', 'Do you often feel %1?']),
    (r'i am (.*)', ['How long have you been %1?', 'Why are you %1?']),
    (r'because (.*)', ['Is that the real reason?', 'What other reasons might there be?']),
    (r'my mother (.*)', ['Tell me more about your mother.', 'How does your mother influence you?']),
    (r'i need (.*)', ['Why do you need %1?', 'Would getting %1 help you?']),
]

def get_eliza_response(user_input):
    user_input = user_input.lower()

    for pattern, responses in rules:
        match = re.match(pattern, user_input)

        if match:
            response = random.choice(responses)

            # only replace if group exists
            if "%1" in response and match.groups():
                return response.replace("%1", match.group(1))
            else:
                return response

    return "Tell me more about that."

if __name__ == "__main__":
    print("ELIZA Chatbot")
    print("Type 'quit' to stop.\n")

    while True:
        user = input("You: ")

        if user.lower() == "quit":
            print("ELIZA: Goodbye!")
            break

        print("ELIZA:", get_eliza_response(user))