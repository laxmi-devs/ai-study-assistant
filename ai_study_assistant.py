import anthropic

# ─────────────────────────────────────────
#  AI Study Assistant — Python CLI Version
#  Powered by Anthropic Claude API
# ─────────────────────────────────────────

SUBJECTS = {
    "1": "General",
    "2": "DBMS",
    "3": "Algorithms",
    "4": "Web Technologies",
    "5": "Computer Graphics",
    "6": "Mathematics",
}

QUICK_PROMPTS = {
    "q1": "Explain with a simple example",
    "q2": "Give me 5 MCQs on this topic",
    "q3": "Summarize in 5 key points",
    "q4": "What are common exam questions on this topic?",
}

def get_system_prompt(subject):
    return f"""You are an expert AI Study Assistant for engineering students in India (VTU curriculum).
The student is currently studying: {subject}.

Your style:
- Explain concepts clearly with real-world examples
- Use structured formatting with bullet points and numbering
- For code examples, write clean and well-commented code
- For MCQs, give 4 options and mark the correct answer
- Keep answers concise but complete
- Use encouraging and student-friendly language
- Mention exam tips or common mistakes when relevant

Always be helpful, accurate, and easy to understand."""


def print_banner():
    print("\n" + "="*55)
    print("       🎓  AI STUDY ASSISTANT  🤖")
    print("       Powered by Claude (Anthropic)")
    print("="*55)


def select_subject():
    print("\n📚 Select a Subject:")
    for key, name in SUBJECTS.items():
        print(f"  [{key}] {name}")
    while True:
        choice = input("\nEnter number (1-6): ").strip()
        if choice in SUBJECTS:
            print(f"✅ Subject set to: {SUBJECTS[choice]}")
            return SUBJECTS[choice]
        print("❌ Invalid choice. Try again.")


def show_quick_prompts():
    print("\n⚡ Quick Prompts (type the code or write your own question):")
    for key, prompt in QUICK_PROMPTS.items():
        print(f"  [{key}] {prompt}")


def chat(client, conversation_history, subject):
    print("\n" + "-"*55)
    print(f"💬 Chat started | Subject: {subject}")
    print("   Type 'quit' to exit | 'subject' to change subject")
    print("   Type 'clear' to clear chat history")
    print("-"*55)
    show_quick_prompts()
    print()

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            continue

        if user_input.lower() == "quit":
            print("\n👋 Goodbye! Keep studying hard! 🚀")
            break

        if user_input.lower() == "subject":
            subject = select_subject()
            conversation_history.clear()
            print("🔄 Chat history cleared for new subject.")
            show_quick_prompts()
            continue

        if user_input.lower() == "clear":
            conversation_history.clear()
            print("🗑️  Chat history cleared.\n")
            continue

        # Handle quick prompt codes
        if user_input.lower() in QUICK_PROMPTS:
            user_input = QUICK_PROMPTS[user_input.lower()]
            print(f"📌 Using: {user_input}")

        # Add user message to history
        conversation_history.append({
            "role": "user",
            "content": user_input
        })

        print("\n🤖 Assistant: ", end="", flush=True)

        try:
            # Call Claude API with streaming
            with client.messages.stream(
                model="claude-sonnet-4-20250514",
                max_tokens=1000,
                system=get_system_prompt(subject),
                messages=conversation_history,
            ) as stream:
                full_response = ""
                for text in stream.text_stream:
                    print(text, end="", flush=True)
                    full_response += text

            print("\n")

            # Add assistant reply to history
            conversation_history.append({
                "role": "assistant",
                "content": full_response
            })

        except anthropic.AuthenticationError:
            print("\n❌ Invalid API key. Please check your key.\n")
            break
        except anthropic.APIConnectionError:
            print("\n❌ No internet connection. Please check your network.\n")
        except Exception as e:
            print(f"\n❌ Error: {e}\n")


def main():
    print_banner()

    # ── Enter your Anthropic API key here ──
    API_KEY = "your-api-key-here"  # 👈 Replace with your actual key

    if API_KEY == "your-api-key-here":
        print("\n⚠️  Please set your Anthropic API key in the script.")
        print("   Get your key from: https://console.anthropic.com/")
        print("   Replace 'your-api-key-here' with your actual key.\n")
        return

    client = anthropic.Anthropic(api_key=API_KEY)
    conversation_history = []

    subject = select_subject()
    chat(client, conversation_history, subject)


if __name__ == "__main__":
    main()
