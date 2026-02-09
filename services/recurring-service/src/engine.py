from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta

def calculate_next_due_date(current_due_date: datetime, interval: str) -> datetime:
    if interval == "DAILY":
        return current_due_date + timedelta(days=1)
    elif interval == "WEEKLY":
        return current_due_date + timedelta(weeks=1)
    elif interval == "MONTHLY":
        return current_due_date + relativedelta(months=1)
    return current_due_date
