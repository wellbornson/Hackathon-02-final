import time
import schedule
from datetime import datetime
from sqlmodel import Session, select, Field, SQLModel
from .db import engine

class TaskReminder(SQLModel, table=True):
    __tablename__ = "task_reminders"
    id: int = Field(default=None, primary_key=True)
    task_id: int
    remind_at: datetime
    sent: bool = Field(default=False)

def check_reminders():
    print(f"[{datetime.now()}] Checking for due reminders...")
    with Session(engine) as session:
        statement = select(TaskReminder).where(TaskReminder.sent == False, TaskReminder.remind_at <= datetime.utcnow())
        results = session.exec(statement).all()
        
        for reminder in results:
            print(f"🔔 ALERT: Task {reminder.task_id} is due! (Scheduled: {reminder.remind_at})")
            # In a real app, send Push/Email here
            reminder.sent = True
            session.add(reminder)
        
        if results:
            session.commit()
            print(f"Processed {len(results)} reminders.")

def start_scheduler():
    schedule.every(1).minutes.do(check_reminders)
    
    print("Reminder service started...")
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    start_scheduler()
