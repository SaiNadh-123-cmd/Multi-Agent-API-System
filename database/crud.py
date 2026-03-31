from sqlalchemy.orm import Session
from . import models
from datetime import datetime

# --- Tasks ---
def get_tasks(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Task).offset(skip).limit(limit).all()

def create_task(db: Session, title: str, description: str = None, due_date: datetime = None):
    db_task = models.Task(title=title, description=description, due_date=due_date)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def update_task_status(db: Session, task_id: int, status: str):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if task:
        task.status = status
        db.commit()
        db.refresh(task)
    return task

# --- Notes ---
def get_notes(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Note).offset(skip).limit(limit).all()

def create_note(db: Session, title: str, content: str, tags: str = None):
    db_note = models.Note(title=title, content=content, tags=tags)
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note

# --- Calendar Events ---
def get_events(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Event).offset(skip).limit(limit).all()

def create_event(db: Session, title: str, start_time: datetime, end_time: datetime, location: str = None, description: str = None):
    db_event = models.Event(
        title=title, 
        start_time=start_time, 
        end_time=end_time, 
        location=location, 
        description=description
    )
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    return db_event
