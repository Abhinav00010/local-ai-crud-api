
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import crud
import requests

from database import engine, SessionLocal
from schemas import NoteCreate, NoteResponse

from ai import generate_answer
from schemas import AIRequest, AIResponse
# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Database session dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return {"message": "Local AI CRUD API is running!"}

# CREATE
@app.post("/notes", response_model=NoteResponse)
def create_note(note: NoteCreate, db: Session = Depends(get_db)):
    return crud.create_note(db, note)

# READ ALL
@app.get("/notes", response_model=list[NoteResponse])
def read_notes(db: Session = Depends(get_db)):
    return crud.get_notes(db)

# READ ONE
@app.get("/notes/{note_id}", response_model=NoteResponse)
def read_note(note_id: int, db: Session = Depends(get_db)):
    note = crud.get_note(db, note_id)

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    return note

# UPDATE
@app.put("/notes/{note_id}", response_model=NoteResponse)
def update_note(note_id: int, note: NoteCreate, db: Session = Depends(get_db)):
    updated_note = crud.update_note(db, note_id, note)

    if not updated_note:
        raise HTTPException(status_code=404, detail="Note not found")

    return updated_note

# DELETE
@app.delete("/notes/{note_id}")
def remove_note(note_id: int, db: Session = Depends(get_db)):
    deleted_note = crud.delete_note(db, note_id)

    if not deleted_note:
        raise HTTPException(status_code=404, detail="Note not found")

    return {"message": "Note deleted successfully"}


# AI QUESTION AND ANSWER
@app.post("/ai/ask", response_model=AIResponse)
def ask_ai(request: AIRequest, db: Session = Depends(get_db)):

    try:
        answer = generate_answer(request.question)

    except requests.RequestException:
        raise HTTPException(
            status_code=503,
            detail="Unable to connect to Ollama"
        )

    history = crud.save_ai_history(
        db,
        request.question,
        answer
    )

    return history

# GET AI QUESTION AND ANSWER HISTORY
@app.get("/ai/history", response_model=list[AIResponse])
def read_ai_history(db: Session = Depends(get_db)):
    return crud.get_ai_history(db)