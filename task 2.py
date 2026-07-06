# Financial Chatbot Prototype

def simple_chatbot(user_query):
    query = user_query.lower().strip()

    if query == "what is the total revenue?":
        return (
            "Microsoft Total Revenue:\n"
            "- 2023: $211.9 Billion\n"
            "- 2024: $245.1 Billion\n"
            "- 2025: $281.7 Billion"
        )

    elif query == "how has revenue changed over the years?":
        return (
            "Revenue has increased consistently:\n"
            "2023 → 2024: +$33.2 Billion\n"
            "2024 → 2025: +$36.6 Billion"
        )

    elif query == "what is the net income?":
        return (
            "Microsoft Net Income:\n"
            "- 2023: $72.4 Billion\n"
            "- 2024: $88.1 Billion\n"
            "- 2025: $101.8 Billion"
        )

    elif query == "how has net income changed over the last year?":
        return (
            "Net income increased from "
            "$88.1 Billion in 2024 "
            "to $101.8 Billion in 2025."
        )

    elif query == "what are the total assets?":
        return (
            "Microsoft Total Assets:\n"
            "- 2023: $411.98 Billion\n"
            "- 2024: $512.16 Billion\n"
            "- 2025: $602.41 Billion"
        )

    else:
        return (
            "Sorry, I can only answer the predefined financial questions."
        )


print("========================================")
print(" Microsoft Financial Chatbot Prototype")
print(" Type 'exit' to quit")
print("========================================")

while True:
    user = input("\nYou: ")

    if user.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    print("Chatbot:", simple_chatbot(user))