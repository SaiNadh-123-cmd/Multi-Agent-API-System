import os
from langchain.tools import tool
from datetime import datetime
from database.connection import SessionLocal
import database.crud as crud

@tool
def add_task(title: str, description: str = None, due_date: str = None) -> str:
    """Creates a new task.
    Args:
        title: The title of the task.
        description: Details about the task.
        due_date: The due date in 'YYYY-MM-DD HH:MM:SS' format.
    """
    db = SessionLocal()
    try:
        parsed_date = datetime.strptime(due_date, "%Y-%m-%d %H:%M:%S") if due_date else None
        task = crud.create_task(db, title, description, parsed_date)
        return f"Task '{task.title}' created with ID {task.id}."
    except Exception as e:
        return f"Error creating task: {str(e)}"
    finally:
        db.close()

@tool
def get_all_tasks() -> str:
    """Retrieves all pending tasks."""
    db = SessionLocal()
    try:
        tasks = crud.get_tasks(db)
        if not tasks:
            return "No tasks found."
        result = [f"ID: {t.id} - {t.title} (Status: {t.status})" for t in tasks]
        return "\n".join(result)
    except Exception as e:
        return f"Error retrieving tasks: {str(e)}"
    finally:
        db.close()

@tool
def add_event(title: str, start_time: str, end_time: str, location: str = None, description: str = None) -> str:
    """Schedules a calendar event.
    Args:
        title: The title of the event.
        start_time: Start time in 'YYYY-MM-DD HH:MM:SS' format.
        end_time: End time in 'YYYY-MM-DD HH:MM:SS' format.
        location: Where the event is taking place.
        description: Additional details.
    """
    db = SessionLocal()
    try:
        parsed_start = datetime.strptime(start_time, "%Y-%m-%d %H:%M:%S")
        parsed_end = datetime.strptime(end_time, "%Y-%m-%d %H:%M:%S")
        event = crud.create_event(db, title, parsed_start, parsed_end, location, description)
        return f"Event '{event.title}' created with ID {event.id}."
    except Exception as e:
        return f"Error creating event: {str(e)}"
    finally:
        db.close()

@tool
def get_all_events() -> str:
    """Retrieves all calendar events."""
    db = SessionLocal()
    try:
        events = crud.get_events(db)
        if not events:
            return "No events found."
        result = [f"ID: {e.id} - {e.title} at {e.start_time}" for e in events]
        return "\n".join(result)
    except Exception as e:
        return f"Error retrieving events: {str(e)}"
    finally:
        db.close()

@tool
def add_note(title: str, content: str, tags: str = None) -> str:
    """Saves a note or piece of information.
    Args:
        title: Title of the note.
        content: The actual body of the note.
        tags: Comma separated tags.
    """
    db = SessionLocal()
    try:
        note = crud.create_note(db, title, content, tags)
        return f"Note '{note.title}' preserved with ID {note.id}."
    except Exception as e:
        return f"Error creating note: {str(e)}"
    finally:
        db.close()

@tool
def get_all_notes() -> str:
    """Retrieves all saved notes."""
    db = SessionLocal()
    try:
        notes = crud.get_notes(db)
        if not notes:
            return "No notes found."
        result = [f"ID: {n.id} - {n.title} (Tags: {n.tags}): {n.content[:20]}..." for n in notes]
        return "\n".join(result)
    except Exception as e:
        return f"Error retrieving notes: {str(e)}"
    finally:
        db.close()

# Export list of all tools
system_tools = [add_task, get_all_tasks, add_event, get_all_events, add_note, get_all_notes]
