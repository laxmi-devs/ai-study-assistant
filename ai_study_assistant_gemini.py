import google.generativeai as genai

# ─────────────────────────────────────────
#  AI Study Assistant — Python CLI Version
#  Powered by Google Gemini API (FREE!)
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
    print("       Powered by Google Gemini (FREE!)")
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


def chat(model, subject):
    print("\n" + "-"*55)
    print(f"💬 Chat started | Subject: {subject}")
    print("   Type 'quit' to exit | 'subject' to change subject")
    print("   Type 'clear' to clear chat history")
    print("-"*55)
    show_quick_prompts()
    print()

    # Start a chat session with Gemini
    system_prompt = get_system_prompt(subject)
    chat_session = model.start_chat(history=[])

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            continue

        if user_input.lower() == "quit":
            print("\n👋 Goodbye! Keep studying hard! 🚀")
            break

        if user_input.lower() == "subject":
            subject = select_subject()
            system_prompt = get_system_prompt(subject)
            chat_session = model.start_chat(history=[])
            print("🔄 Chat history cleared for new subject.")
            show_quick_prompts()
            continue

        if user_input.lower() == "clear":
            chat_session = model.start_chat(history=[])
            print("🗑️  Chat history cleared.\n")
            continue

        # Handle quick prompt codes
        if user_input.lower() in QUICK_PROMPTS:
            user_input = QUICK_PROMPTS[user_input.lower()]
            print(f"📌 Using: {user_input}")

        print("\n🤖 Assistant: ", end="", flush=True)

        try:
            # Send message with system context
            full_message = f"{system_prompt}\n\nStudent question: {user_input}"

            # Use streaming for word-by-word output
            response = chat_session.send_message(
                full_message,
                stream=True
            )

            full_response = ""
            for chunk in response:
                print(chunk.text, end="", flush=True)
                full_response += chunk.text

            print("\n")

        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("💡 Check your API key or internet connection.\n")


def main():
    print_banner()

    # ── Enter your Google Gemini API key here ──
    API_KEY = "your-gemini-api-key-here"  # 👈 Replace with your actual key

    if API_KEY == "your-gemini-api-key-here":
        print("\n⚠️  Please set your Gemini API key in the script.")
        print("   Get your FREE key from: https://aistudio.google.com/")
        print("   Steps: Sign in → Get API Key → Create API Key → Copy")
        print("   Replace 'your-gemini-api-key-here' with your actual key.\n")
        return

    try:
        # Configure Gemini
        genai.configure(api_key=API_KEY)

        # Use Gemini 1.5 Flash — fastest and free!
        model = genai.GenerativeModel(
            model_name="gemini-1.5-flash",
            generation_config={
                "temperature": 0.7,
                "max_output_tokens": 1000,
            }
        )

        print("\n✅ Connected to Google Gemini successfully!")

    except Exception as e:
        print(f"\n❌ Failed to connect: {e}")
        return

    subject = select_subject()
    chat(model, subject)


if __name__ == "__main__":
    main()
