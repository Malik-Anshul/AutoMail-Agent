# AutoMail Agent 📧🤖

An AI-powered Gmail automation agent built using **raw Python**, **Gmail API**, and **LLMs** without using any agent frameworks like LangChain, AutoGen, or CrewAI.

The system reads unread emails, analyzes them using an LLM, generates professional replies, and sends responses with human approval control.

---

# Features 🚀

- Gmail API Integration
- OAuth2 Authentication
- Read Unread Emails
- Extract Email Details
- AI-Powered Reply Generation
- Human Approval Before Sending
- Auto Skip Notifications & Spam
- Modular Agent Architecture
- Raw Python Implementation (No Frameworks)

---

# Tech Stack 🛠️

- Python
- Gmail API
- Groq API
- Llama 3.3 70B Versatile
- OAuth 2.0
- dotenv

---

# Project Structure 📂

```text
AutoMail_Agent/
│
├── Gmail/
│   └── quickstart.py
│
├── LLM/
│   ├── agent.py
│   └── prompts.py
│
├── tools/
│   └── gmail_tools.py
│
├── main.py
├── requirements.txt
├── credentials.json
├── token.json
└── .env
```

---

# Architecture ⚙️

```text
Unread Emails
      ↓
Gmail API
      ↓
Email Extraction Tools
      ↓
LLM Reasoning Layer
      ↓
Reply Generation
      ↓
Human Approval
      ↓
Send Reply
```

---

# Setup Guide 🧩

## 1. Clone Repository

```bash
git clone <your-repo-url>
cd AutoMail_Agent
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Gmail API Setup 🔐

## Step 1 — Create Google Cloud Project

- Open Google Cloud Console
- Create a new project

---

## Step 2 — Enable Gmail API

- APIs & Services
- Library
- Search "Gmail API"
- Enable

---

## Step 3 — Configure OAuth Consent Screen

- Select External
- Add your Gmail as Test User

---

## Step 4 — Create OAuth Credentials

Create:

```text
OAuth Client ID → Desktop Application
```

Download:

```text
credentials.json
```

Place it in project root.

---

# Environment Variables 🔑

Create `.env`

```env
GROQ_API_KEY=your_groq_api_key
```

---

# Run Project ▶️

```bash
python main.py
```

First run opens browser authentication.

After successful login:

```text
token.json
```

gets generated automatically.

---

# Current Capabilities ✅

- Read unread emails
- Generate professional replies
- Skip automated emails
- Send replies through Gmail
- Manual approval workflow

---

# Future Improvements 🧠

- Multi-Agent Architecture
- Autonomous Email Workflows
- Email Classification Agent
- Memory & Context Retention
- RAG over Emails
- Calendar Integration
- Voice Assistant Integration
- AI Executive Assistant

---

# Security Notes ⚠️

Never upload:

```text
credentials.json
token.json
.env
```

Add them to `.gitignore`.

---

# Example Workflow 📬

```text
New Email
   ↓
AI Reads Email
   ↓
LLM Generates Reply
   ↓
User Approval
   ↓
Reply Sent
```

---

# Why This Project? 💡

Most email AI tools rely heavily on frameworks.

This project focuses on understanding:

- OAuth2
- Gmail APIs
- Agent orchestration
- Tool calling
- LLM integration
- Autonomous workflows

using pure Python engineering principles.
