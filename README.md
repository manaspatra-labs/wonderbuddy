# WonderBuddy

**An AI-powered personalized learning companion for children aged 6–16.**

## 1. Project Overview

WonderBuddy is designed to make learning interactive, engaging, and personalized. It adapts explanations, conversations, and quizzes to a child's age group, learning preferences, and selected subjects.

## 2. Key Features

- **Age-Based Learning:** Three age groups - Young Explorers (6-8), Curious Explorers (9-12), and Young Thinkers (13-16).
- **AI Learning Companion:** Subject-based conversations with age-appropriate explanations.
- **Personalization:** Customize explanation style, answer length, tone, examples, response format, and more.
- **Knowledge History:** Save, search, retrieve, and delete previously learned question-and-answer records.
- **Interactive Quizzes:** Age-adaptive multiple-choice questions, hints, and explanations.
- **Conversation Management:** Maintain and manage learning conversations.
- **Child Safety:** Apply age-appropriate content handling and safety considerations.

## 3. MVP Technology Stack

| Component             | Technology                |
|---------------------  |-------------------------  |
| Frontend / UI         | Streamlit                 |
| Backend               | Python 3.11+              |
| Database              | Supabase PostgreSQL       |
| Database Connectivity | SQLAlchemy, psycopg       |
| AI / LLM Provider     | Groq Cloud API            |
| AI Orchestration      | LangChain                 |
| Version Control       | Git and GitHub            |
| Hosting               | Streamlit Community Cloud |
| Dependencies          | pip and requirements.txt  |

## 4. Project Structure

```text

wonderbuddy/
│
├── .streamlit/
│   ├── config.toml
│   └── secrets.toml
│
├── src/
│   └── wonderbuddy/
│       ├── __init__.py
│       │
│       ├── config/
│       │   ├── __init__.py
│       │   ├── settings.py
│       │   └── subject_catalog.py
│       │
│       ├── core/
│       │   ├── __init__.py
│       │   ├── age_adaptation.py
│       │   ├── prompt_builder.py
│       │   └── safety.py
│       │
│       ├── services/
│       │   ├── __init__.py
│       │   ├── chat_service.py
│       │   ├── quiz_service.py
│       │   ├── knowledge_service.py
│       │   └── conversation_service.py
│       │
│       ├── integrations/
│       │   ├── __init__.py
│       │   └── groq_client.py
│       │
│       ├── database/
│       │   ├── __init__.py
│       │   ├── connection.py
│       │   ├── models.py
│       │   └── repositories.py
│       │
│       └── ui/
│           ├── __init__.py
│           ├── age_selection.py
│           ├── subject_selection.py
│           ├── chat.py
│           ├── quiz.py
│           ├── knowledge_history.py
│           └── settings.py
│
├── tests/
│   ├── test_age_adaptation.py
│   ├── test_subject_eligibility.py
│   ├── test_knowledge_history.py
│   └── test_conversation.py
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env.example

Important Notes
1: __init__.py files: These help Python recognize the folders as packages.
2: secrets.toml: Keep real API keys and passwords private. Never upload this file to GitHub.
3: .env.example: Contains placeholder variable names, not real credentials.
4: tests/: Contains automated tests to check that important features work correctly.

**One important setup reminder: Make sure .streamlit/secrets.toml is included in your .gitignore so your private credentials are not pushed to GitHub.

## 5. Local Development Setup

### Prerequisites

- Python 3.11 or later
- Git
- Visual Studio Code
- GitHub account

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/wonderbuddy.git
cd wonderbuddy
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Secrets

Configure the required credentials for:

- Groq API
- Supabase PostgreSQL

For local development, use Streamlit secrets in:

```text
.streamlit/secrets.toml
```

Do not commit API keys, passwords, or other sensitive credentials to GitHub.

### Step 5: Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## 6. Git Workflow

Add and commit your changes:

```bash
git add .
git commit -m "Describe your changes"
git push
```

Create and switch to a new branch:

```bash
git checkout -b feature/your-feature
```

Switch back to the main branch:

```bash
git checkout main
```

Pull the latest changes:

```bash
git pull
```

## 7. Deployment

WonderBuddy is intended to be deployed using **Streamlit Community Cloud**.

Basic deployment steps:

1. Push the project to GitHub.
2. Open [Streamlit Community Cloud](https://share.streamlit.io/).
3. Connect your GitHub account.
4. Select the WonderBuddy repository.
5. Set the main application file to `app.py`.
6. Configure the required secrets in the deployment settings.
7. Deploy the application.

Use Supabase PostgreSQL for persistent hosted data storage rather than relying on local files.

## 8. Important Development Considerations

- Keep age-group rules and subject eligibility separate from the LLM provider.
- Ensure explanations and quizzes are appropriate for the selected age group.
- Keep Knowledge History separate from Conversation History.
- Opening a saved Knowledge History record should retrieve the stored answer without calling the LLM again.
- Preserve the original age group and personalization settings associated with saved records.
- Protect children's privacy and apply appropriate safety measures.
- Never upload secrets or credentials to GitHub.

## 9. Project Status

**Current Phase:** MVP Development

The project will be developed incrementally, starting with the basic application structure and progressing toward AI integration, database connectivity, personalization, quizzes, and deployment.