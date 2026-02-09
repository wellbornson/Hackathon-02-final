from dateutil.rrule import rrulestr
from datetime import datetime, timedelta
from typing import Optional

def calculate_next_occurrence(recurrence_rule: str, last_occurrence_date: datetime) -> Optional[datetime]:
    """
    Calculates the next occurrence date based on the RRULE string and the last occurrence.
    
    Args:
        recurrence_rule: RFC 5545 RRULE string (e.g., "FREQ=DAILY;INTERVAL=1")
        last_occurrence_date: The datetime of the previous task instance (due_date)
        
    Returns:
        The next occurrence datetime, or None if the recurrence has ended.
    """
    try:
        # Create rrule object
        # dtstart is required for proper calculation relative to the specific start time
        rule = rrulestr(recurrence_rule, dtstart=last_occurrence_date)
        
        # Get the next occurrence after the last one
        next_date = rule.after(last_occurrence_date)
        
        return next_date
    except Exception as e:
        print(f"Error calculating recurrence: {e}")
        return None

def validate_recurrence_rule(recurrence_rule: str) -> bool:
    """
    Validates if the RRULE string is parsable.
    """
    try:
        rrulestr(recurrence_rule)
        return True
    except:
        return False
