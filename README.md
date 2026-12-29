# Local AI-Powered CRUD API

A RESTful API built using **Python, FastAPI, SQLite, and Ollama** that supports CRUD operations and local AI-powered question answering. The application stores notes and AI conversation history in a SQLite database and uses **systemd** to manage the API as a Linux service.

## Features

- **CRUD Operations:** Create, read, update, and delete notes.
- **Local AI Integration:** Generate AI responses using Ollama and the Llama 3.2 model.
- **AI History:** Automatically save user questions and AI-generated answers in SQLite.
- **Timestamp Tracking:** Store the date and time of each AI conversation.
- **REST API:** Build and expose endpoints using FastAPI.
- **Automatic Service Management:** Run the API continuously using systemd.
- **Automatic Restart:** Restart the API automatically if the process crashes.
- **API Documentation:** Interactive API testing through Swagger UI.

## Technology Stack

| Technology     | Purpose                       |
| -------------- | ----------------------------- |
| Python         | Backend programming           |
| FastAPI        | REST API development          |
| SQLite         | Database                      |
| SQLAlchemy     | Database ORM                  |
| Ollama         | Local AI model execution      |
| Llama 3.2 (3B) | AI language model             |
| Requests       | Communication with Ollama API |
| Uvicorn        | ASGI server                   |
| Linux systemd  | Service management            |

## Project Structure

```text
local-ai-crud-api/
│
├── .gitignore
├── README.md
├── requirements.txt
├── local-ai-api.service
│
├── main.py
├── ai.py
├── crud.py
├── database.py
├── models.py
├── schemas.py
│
├── notes.db          # Created automatically at runtime
└── venv/             # Python virtual environment (not committed)
```

## Prerequisites

Before running the project, install:

- Python 3
- pip
- Ollama
- Git
- Linux environment (Ubuntu recommended)

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Abhinav00010/local-ai-crud-api.git
cd local-ai-crud-api
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and configure Ollama

Install Ollama using the official installation instructions:

https://ollama.com/download

Download the Llama 3.2 model:

```bash
ollama pull llama3.2:3b
```

Verify the model:

```bash
ollama list
```

Test the model:

```bash
ollama run llama3.2:3b
```

Ollama provides the local AI model that generates responses for the application.

## Running the Application

Start the FastAPI application using Uvicorn:

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

### Interactive API Documentation

Open Swagger UI in your browser:

```text
http://127.0.0.1:8000/docs
```

You can use Swagger UI to execute and test all available API endpoints.

## API Endpoints

### 1. Root Endpoint

| Method | Endpoint | Description                      |
| ------ | -------- | -------------------------------- |
| GET    | `/`      | Check whether the API is running |

Example response:

```json
{
  "message": "Local AI CRUD API is running!"
}
```

### 2. Notes CRUD Operations

| Method | Endpoint           | Description              |
| ------ | ------------------ | ------------------------ |
| POST   | `/notes`           | Create a new note        |
| GET    | `/notes`           | Retrieve all notes       |
| GET    | `/notes/{note_id}` | Retrieve a specific note |
| PUT    | `/notes/{note_id}` | Update an existing note  |
| DELETE | `/notes/{note_id}` | Delete a note            |

#### Create a Note

**POST `/notes`**

Request body:

```json
{
  "title": "Python",
  "content": "Learning FastAPI and Python"
}
```

#### Retrieve All Notes

**GET `/notes`**

Returns all stored notes.

#### Retrieve a Specific Note

**GET `/notes/1`**

Returns the note with ID 1.

#### Update a Note

**PUT `/notes/1`**

Request body:

```json
{
  "title": "FastAPI",
  "content": "Learning FastAPI CRUD operations"
}
```

#### Delete a Note

**DELETE `/notes/1`**

Deletes the note with ID 1.

The API returns an HTTP 404 response if the requested note does not exist.

### 3. Local AI Question Answering

**POST `/ai/ask`**

This endpoint accepts a user question, sends it to the locally running Ollama model, receives the generated answer, and stores both the question and answer in the SQLite database.

Request body:

```json
{
  "question": "Explain artificial intelligence in simple words."
}
```

Example response:

```json
{
  "id": 1,
  "question": "Explain artificial intelligence in simple words.",
  "answer": "Artificial intelligence is a way to make computers perform tasks that normally require human intelligence.",
  "created_at": "2026-12-29T15:10:28"
}
```

The answer shown above is illustrative; actual responses are generated by the local model.

### 4. Retrieve AI Conversation History

**GET `/ai/history`**

Retrieves previously stored AI questions and answers, including their timestamps.

Example response:

```json
[
  {
    "id": 2,
    "question": "Explain how systemd works in simple words.",
    "answer": "Systemd is a system and service manager for Linux.",
    "created_at": "2026-12-29T15:10:28"
  },
  {
    "id": 1,
    "question": "Explain artificial intelligence in simple words.",
    "answer": "Artificial intelligence enables computers to perform intelligent tasks.",
    "created_at": "2026-12-29T15:10:28"
  }
]
```

The endpoint returns the newest records first.

## Database Design

The application uses SQLite as its database and SQLAlchemy as its ORM.

The database file `notes.db` is created automatically when the application runs.

### Notes Table

| Column  | Description                  |
| ------- | ---------------------------- |
| id      | Unique note ID (Primary Key) |
| title   | Note title                   |
| content | Note content                 |

### AI History Table

| Column     | Description                       |
| ---------- | --------------------------------- |
| id         | Unique history ID (Primary Key)   |
| question   | User's question                   |
| answer     | AI-generated response             |
| created_at | Date and time of the conversation |

## Local AI Integration Workflow

The AI question-answering process works as follows:

1. The user sends a question to the `/ai/ask` endpoint.
2. FastAPI receives the request.
3. The application sends the question to the Ollama API.
4. Ollama processes the question using the Llama 3.2 (3B) model.
5. The generated answer is returned to the application.
6. The question, answer, and timestamp are saved in the SQLite database.
7. FastAPI returns the response to the user.

The AI model runs locally through Ollama rather than relying on a cloud-based AI API.

## Linux systemd Service Configuration

The project includes a systemd service file:

```text
local-ai-api.service
```

It allows the FastAPI application to run as a Linux background service.

### Service Installation

Copy the service file:

```bash
sudo cp local-ai-api.service /etc/systemd/system/
```

Reload systemd:

```bash
sudo systemctl daemon-reload
```

Enable the service at startup:

```bash
sudo systemctl enable local-ai-api
```

Start the service:

```bash
sudo systemctl start local-ai-api
```

### Check Service Status

```bash
sudo systemctl status local-ai-api
```

### Restart the Service

```bash
sudo systemctl restart local-ai-api
```

### Stop the Service

```bash
sudo systemctl stop local-ai-api
```

### View Service Logs

Display recent logs:

```bash
sudo journalctl -u local-ai-api -n 50 --no-pager
```

Follow logs continuously:

```bash
sudo journalctl -u local-ai-api -f
```

### Automatic Restart

The service configuration includes:

```ini
Restart=always
RestartSec=5
```

This instructs systemd to restart the application when its process exits.

**Important:** The included service file uses the original development environment's absolute paths and Linux username. When installing on another machine, update `User`, `WorkingDirectory`, and `ExecStart` to match that machine's project location and virtual environment.

## Error Handling

The application includes basic error handling:

- HTTP 404 is returned when a requested note does not exist.
- HTTP 503 is returned when the application cannot connect to Ollama.
- FastAPI validates incoming request data using Pydantic schemas.

## Testing

The following functionality has been implemented and tested:

- FastAPI application startup.
- Notes creation using POST.
- Notes retrieval using GET.
- Notes updating using PUT.
- Notes deletion using DELETE.
- Handling requests for nonexistent notes.
- Local AI response generation using Ollama.
- Saving AI questions and answers in SQLite.
- Retrieving AI conversation history.
- Recording timestamps for AI history.
- Running the API through systemd.
- Automatic service restart after process termination.
- Monitoring application logs using journalctl.

## Project Outcome

This project demonstrates the development of a local AI-powered backend application using Python and FastAPI.

It combines REST API development, database operations, local Large Language Model integration, and Linux service management in a single project.

The application provides note management functionality, local AI question answering, persistent conversation history, and automatic service management.

## Author

**Abhinav Vibhuthi**

GitHub: https://github.com/Abhinav00010

Project Repository: https://github.com/Abhinav00010/local-ai-crud-api
