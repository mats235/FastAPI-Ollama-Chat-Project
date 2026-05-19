# FastAPI Ollama Chat Project

A full-stack AI chat application built with FastAPI backend and Streamlit frontend,
powered by local Ollama (llama3.1:8b) model.

---

## Features

- User Registration with password validation
- User Login with JWT token authentication
- Protected AI chat endpoint
- Streamlit frontend with chat interface
- Local AI responses using Ollama llama3.1:8b

---

## Project Structure

fastapi_ollama_project/
│
├── main.py                  # FastAPI app entry point
├── database.py              # Database connection setup
├── models.py                # Database table structure
├── schemas.py               # Request and response schemas
├── dependencies.py          # JWT token verification
├── app.py                   # Streamlit frontend
│
├── routes/
│   ├── auth.py              # Register and Login endpoints
│   └── query.py             # Ollama query endpoint
│
├── services/
│   ├── auth_service.py      # Password hashing and JWT logic
│   └── ollama_service.py    # Ollama model integration
│
├── .env.example             # Environment variables template
├── requirements.txt         # Project dependencies
└── README.md                # Project documentation

---

## Requirements

- Python 3.9+
- Ollama installed on your system
- llama3.1:8b model pulled in Ollama

---

## Installation & Setup

### 1. Clone the repository
git clone https://github.com/yourusername/fastapi_ollama_project.git
cd fastapi_ollama_project

### 2. Create and activate virtual environment
python -m venv venv
source venv/bin/activate        # Linux / Mac
venv\Scripts\activate           # Windows

### 3. Install dependencies
pip install -r requirements.txt

### 4. Setup environment variables
cp .env.example .env

Open .env and fill in your values:
DATABASE_URL=sqlite:///./users.db
SECRET_KEY=your_super_secret_key_here
JWT_EXPIRE_MINUTES=30
OLLAMA_URL=http://localhost:11434

Generate a secret key using:
python -c "import secrets; print(secrets.token_hex(32))"

### 5. Setup Ollama
Make sure Ollama is installed and running:
ollama serve

Pull the llama3.1:8b model:
ollama pull llama3.1:8b

---

## Running the Project

You need two terminals running simultaneously:

### Terminal 1 — Start FastAPI backend
uvicorn main:app --reload

FastAPI will run at: http://localhost:8000
API Docs available at: http://localhost:8000/docs

### Terminal 2 — Start Streamlit frontend
streamlit run app.py

Streamlit will run at: http://localhost:8501

---

## API Endpoints

| Method | Endpoint         | Description              | Protected |
|--------|-----------------|--------------------------|-----------|
| GET    | /               | Welcome message          | No        |
| POST   | /auth/register  | Register new user        | No        |
| POST   | /auth/login     | Login and get JWT token  | No        |
| POST   | /query/         | Send query to Ollama     | Yes       |

---

## How to Use

1. Open http://localhost:8501 in your browser
2. Go to Register page and create an account
3. Go to Login page and login with your credentials
4. Start chatting with Llama 3.1 AI model

---

## Environment Variables

| Variable            | Description                        |
|--------------------|------------------------------------|
| DATABASE_URL        | SQLite database file path          |
| SECRET_KEY          | Secret key for JWT token signing   |
| JWT_EXPIRE_MINUTES  | JWT token expiry time in minutes   |
| OLLAMA_URL          | Local Ollama service URL           |

---

## Tech Stack

| Layer     | Technology              |
|-----------|------------------------|
| Backend   | FastAPI                 |
| Frontend  | Streamlit               |
| Database  | SQLite + SQLAlchemy     |
| Auth      | JWT (python-jose)       |
| Password  | Bcrypt (passlib)        |
| AI Model  | Ollama llama3.1:8b      |

---

## Notes

- The database file users.db will be created automatically on first run
- Every login starts with a fresh chat history
- Make sure Ollama is running before starting the FastAPI server
- Never share or commit your .env file