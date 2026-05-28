# 🎓 AI Study Assistant

> An AI-powered study assistant for engineering students — built with Python and Claude API.

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python)
![Claude API](https://img.shields.io/badge/Claude-Anthropic-orange?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)

---

## 📌 About the Project

**AI Study Assistant** is a command-line application that helps engineering students
get instant answers, explanations, MCQs, and summaries for their subjects — powered
by Anthropic's Claude AI.

Built as a personal project to make studying smarter and faster. 🚀

---

## ✨ Features

- 🧠 **AI-powered answers** — Get clear explanations for any topic
- 📚 **Subject-wise context** — DBMS, Algorithms, Web Tech, Computer Graphics, Math
- ⚡ **Quick prompts** — Generate MCQs, summaries, examples in one command
- 💬 **Multi-turn conversation** — AI remembers the full chat context
- 📡 **Streaming responses** — Text appears word by word in real time
- 🔐 **Secure API key** — Managed via `.env` file, never hardcoded

---

## 🛠️ Tech Stack

| Technology | Usage |
|---|---|
| Python 3.8+ | Core programming language |
| Anthropic Claude API | AI responses |
| python-dotenv | Secure API key management |
| Git & GitHub | Version control |

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/laxmi-devs/ai-study-assistant.git
cd ai-study-assistant
```

### 2. Install dependencies
```bash
pip install anthropic python-dotenv
```

### 3. Create a `.env` file
```bash
ANTHROPIC_API_KEY=your-api-key-here
```
> Get your free API key from [console.anthropic.com](https://console.anthropic.com)

### 4. Run the app
```bash
python ai_study_assistant.py
```

---

## 🚀 How to Use

```
🎓  AI STUDY ASSISTANT  🤖
═══════════════════════════════════════════════════════

📚 Select a Subject:
  [1] General
  [2] DBMS
  [3] Algorithms
  [4] Web Technologies
  [5] Computer Graphics
  [6] Mathematics
```

### Quick Prompt Codes

| Code | Action |
|---|---|
| `q1` | Explain with a simple example |
| `q2` | Give me 5 MCQs on this topic |
| `q3` | Summarize in 5 key points |
| `q4` | Common exam questions |
| `subject` | Change subject |
| `clear` | Clear chat history |
| `quit` | Exit the app |

---

## 💡 Example Usage

```
You: Explain normalization in DBMS

🤖 Assistant:
Normalization is the process of organizing a database to reduce
redundancy and improve data integrity...

1NF → 2NF → 3NF → BCNF

Example:
  Before: Student(ID, Name, Course, Teacher)
  After:  Student(ID, Name) + Course(CourseID, Teacher)
```

---

## 📁 Project Structure

```
ai-study-assistant/
│
├── ai_study_assistant.py   # Main application file
├── .env                    # API key (never commit this!)
├── .gitignore              # Ignores .env and cache files
└── README.md               # Project documentation
```

---

## 🔐 Security

- API key is stored in `.env` file
- `.env` is listed in `.gitignore` — never pushed to GitHub
- No sensitive data is hardcoded in the source code

---

## 🎯 What I Learned

- Integrating third-party REST APIs in Python
- Streaming API responses in real time
- Secure credential management using environment variables
- Building interactive CLI applications
- Version control with Git and GitHub

---

## 🔮 Future Improvements

- [ ] Web interface using Flask
- [ ] Save chat history to a database
- [ ] Voice input/output support
- [ ] PDF notes generator
- [ ] Deploy online for browser access

---

## 👩‍💻 Author

**Laxmi**
- GitHub: [@laxmi-devs](https://github.com/laxmi-devs)
- Engineering Student | Python & AI Enthusiast

---

## 📄 License

This project is licensed under the MIT License.

---

> ⭐ If you found this helpful, please give it a star on GitHub!
