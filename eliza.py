from nltk.chat.util import Chat, reflections

# Custom ELIZA-style rules
pairs = [
    [
        r"hi|hello|hey",
        ["Hello! How are you feeling today?"]
    ],
    [
        r"my name is (.*)",
        ["Hello %1, nice to meet you."]
    ],
    [
        r"i feel (.*)",
        ["Why do you feel %1?"]
    ],
    [
        r"i am tired",
        ["Why do you think you are tired?"]
    ],
    [
        r"because (.*)",
        ["Is that the real reason?"]
    ],
    [
        r"my mother is (.*)",
        ["Tell me more about your mother."]
    ],
    [
        r"i need (.*)",
        ["Why do you need %1?"]
    ]
]

# Create chatbot object
chatbot = Chat(pairs, reflections)


def get_eliza_response(user_input: str) -> str:
    response = chatbot.respond(user_input)
    return response if response else "Please tell me more."


if __name__ == "__main__":
    print("ELIZA Chatbot")
    print("Type 'quit' to stop.\n")

    while True:
        user = input("You: ")

        if user.lower() == "quit":
            print("ELIZA: Goodbye!")
            break

        print("ELIZA:", get_eliza_response(user))