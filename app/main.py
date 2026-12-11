
def main():
    print("Welcome to NexaAI — Your Intelligent Personal Assistant")
    print("Type 'exit', 'quit' or 'bye' to end the conversation.")

    count = 0

    while True:
        user_message = input("You: ").strip()

        if user_message.lower() in ["exit", "quit", "bye"]:
            print("NexaAI: Goodbye!")
            print("NexaAI: You have sent", count, "messages.")
            break

        if user_message == "":
            print("NexaAI: Please enter a message.")
            continue

        print("NexaAI: You said:", user_message)
        count += 1


if __name__ == "__main__":
    main()
