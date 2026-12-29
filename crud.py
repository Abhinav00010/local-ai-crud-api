
from sqlalchemy.orm import Session
from models import Note
from schemas import NoteCreate

# Create a note
def create_note(db: Session, note: NoteCreate):
    new_note = Note(
        title=note.title,
        content=note.content
    )
    db.add(new_note)
    db.commit()
    db.refresh(new_note)
    return new_note

# Get all notes
def get_notes(db: Session):
    return db.query(Note).all()

# Get a note by ID
def get_note(db: Session, note_id: int):
    return db.query(Note).filter(Note.id == note_id).first()

# Update a note
def update_note(db: Session, note_id: int, note: NoteCreate):
    existing_note = get_note(db, note_id)

    if existing_note:
        existing_note.title = note.title
        existing_note.content = note.content
        db.commit()
        db.refresh(existing_note)

    return existing_note

# Delete a note
def delete_note(db: Session, note_id: int):
    existing_note = get_note(db, note_id)

    if existing_note:
        db.delete(existing_note)
        db.commit()

    return existing_note



from models import AIHistory

def save_ai_history(db: Session, question: str, answer: str):
    history = AIHistory(
        question=question,
        answer=answer
    )

    db.add(history)
    db.commit()
    db.refresh(history)

    return history


def get_ai_history(db: Session):
    return db.query(AIHistory).order_by(AIHistory.id.desc()).all()
