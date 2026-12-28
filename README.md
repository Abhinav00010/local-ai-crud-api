# Local AI-Powered CRUD API

A locally hosted AI-powered REST API built using **Python, FastAPI, SQLite, SQLAlchemy, and Ollama**.

This project provides CRUD (Create, Read, Update, Delete) operations for managing notes and integrates a locally running **Llama 3.2 (3B)** language model to answer user questions. Questions and AI-generated responses are stored in an SQLite database.

The application runs as a Linux background service using **systemd**, supporting automatic restart after unexpected failures and service monitoring through `journalctl`.

## Features

- RESTful CRUD API for managing notes.
- SQLite database integration using SQLAlchemy ORM.
- Local AI integration using Ollama.
- Llama 3.2 (3B) model for generating AI responses.
- AI question-and-answer history stored in SQLite.
- Interactive API documentation using FastAPI Swagger UI.
- Linux systemd service configuration.
- Automatic service restart after unexpected crashes.
- Application logs and monitoring using journalctl.

## Technology Stack

| Technology     | Purpose                       |
| -------------- | ----------------------------- |
| Python         | Backend programming language  |
| FastAPI        | REST API framework            |
| Uvicorn        | ASGI application server       |
| SQLite         | Database                      |
| SQLAlchemy     | Database ORM                  |
| Pydantic       | Data validation               |
| Ollama         | Local LLM runtime             |
| Llama 3.2 (3B) | Local language model          |
| Linux systemd  | Background service management |

## Project Structure

```text
local-ai-crud-api/
│
├── main.py          # FastAPI application and API routes
├── database.py      # Database connection configuration
├── models.py        # SQLAlchemy database models
├── schemas.py       # Pydantic request and response schemas
├── crud.py          # Database CRUD operations
├── ai.py            # Ollama AI integration
├── notes.db         # SQLite database (created at runtime)
├── README.md        # Project documentation
└── venv/            # Python virtual environment (not committed)
```

The systemd service configuration is stored separately at:

```text
/etc/systemd/system/local-ai-api.service
```

## Requirements

- Ubuntu or another compatible Linux distribution
- Python 3
- pip and Python virtual environment support
- FastAPI and Uvicorn
- SQLite
- Ollama
- Llama 3.2 (3B) model

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Abhinav00010/local-ai-crud-api.git
cd local-ai-crud-api
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn sqlalchemy requests
```

### 4. Install Ollama

Install Ollama by following the official instructions:

https://ollama.com/download

### 5. Download the Llama model

```bash
ollama pull llama3.2:3b
```

Verify the installed model:

```bash
ollama list
```

Make sure the Ollama service is running before using the AI endpoint.

## Running the Application

### Development Mode

Start the FastAPI development server:

```bash
uvicorn main:app --reload
```

The application will be available at:

- API root: http://127.0.0.1:8000/
- Swagger documentation: http://127.0.0.1:8000/docs

### Background Service Mode

The application can also be managed through systemd. See the systemd configuration section below.

Do not run the development server and systemd service simultaneously on the same port.

## API Endpoints

### Notes CRUD API

| HTTP Method | Endpoint           | Description             |
| ----------- | ------------------ | ----------------------- |
| POST        | `/notes`           | Create a new note       |
| GET         | `/notes`           | Retrieve all notes      |
| GET         | `/notes/{note_id}` | Retrieve a note by ID   |
| PUT         | `/notes/{note_id}` | Update an existing note |
| DELETE      | `/notes/{note_id}` | Delete a note           |

### Example: Create a Note

**POST** `/notes`

Request body:

```json
{
  "title": "Learning FastAPI",
  "content": "Building my Local AI CRUD API project."
}
```

### Example: Retrieve All Notes

**GET** `/notes`

Returns the available notes in JSON format.

### Local AI Endpoint

**POST** `/ai/ask`

This endpoint accepts a question, sends it to the locally running Ollama model, receives the generated response, and stores both the question and answer in the SQLite database.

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
  "answer": "Artificial intelligence enables computers to perform tasks that normally require human intelligence."
}
```

The actual response is generated by the local Llama model and may vary.

## Database Design

The application uses SQLite with two database tables.

### 1. Notes

Stores records managed through CRUD operations.

| Column  | Description  |
| ------- | ------------ |
| id      | Primary key  |
| title   | Note title   |
| content | Note content |

### 2. AI History

Stores questions submitted to the AI endpoint and their generated answers.

| Column   | Description           |
| -------- | --------------------- |
| id       | Primary key           |
| question | User's question       |
| answer   | AI-generated response |

## Ollama Integration

The project uses Ollama to execute the Llama 3.2 (3B) model locally.

The AI integration is implemented in `ai.py`.

When a user submits a question through `/ai/ask`:

1. FastAPI receives and validates the question.
2. The application sends the question to the Ollama API.
3. The local Llama model generates a response.
4. The generated response is returned through the API.
5. The question and answer are saved in SQLite.

AI response generation does not depend on a cloud-based AI API.

## Systemd Service Configuration

The application is configured to run as a Linux background service using systemd.

Service file:

```text
/etc/systemd/system/local-ai-api.service
```

Configuration:

```ini
[Unit]
Description=Local AI CRUD API
After=network.target ollama.service
Wants=ollama.service

[Service]
User=abhinav
WorkingDirectory=/home/abhinav/local-ai-crud-api
ExecStart=/home/abhinav/local-ai-crud-api/venv/bin/uvicorn main:app --host 0.0.0.0 --port 8000
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

**Note:** Update the `User` and `WorkingDirectory` values to match the username and project location on another Linux machine.

### Enable and Start the Service

```bash
sudo systemctl daemon-reload
sudo systemctl enable local-ai-api
sudo systemctl start local-ai-api
```

### Check Service Status

```bash
sudo systemctl status local-ai-api
```

### View Service Logs

```bash
sudo journalctl -u local-ai-api -n 50 --no-pager
```

For continuous live logs:

```bash
sudo journalctl -u local-ai-api -f
```

### Test Automatic Restart

Simulate an unexpected application crash:

```bash
sudo systemctl kill -s SIGKILL local-ai-api
```

After a few seconds, verify the service:

```bash
sudo systemctl status local-ai-api
```

The service should automatically restart because `Restart=always` is configured.

## Testing and Verification

The following functionality was implemented and tested:

- FastAPI application startup and API documentation.
- Creating, retrieving, updating, and deleting notes.
- SQLite database connectivity and persistence.
- Local Ollama model execution.
- AI question submission through `/ai/ask`.
- Saving AI questions and answers in SQLite.
- Running FastAPI through systemd.
- Automatic service restart after a simulated crash.
- Application log monitoring using journalctl.

## Project Outcome

This project demonstrates the development of a locally hosted AI-powered REST API with database-backed CRUD functionality and local language-model integration.

It also demonstrates Linux system administration concepts through systemd service configuration, background application execution, automatic crash recovery, and log monitoring.

The application combines backend API development, database management, local AI integration, and Linux service management in one project.

## Author

**Abhinav Vibhuthi**

GitHub: https://github.com/Abhinav00010
