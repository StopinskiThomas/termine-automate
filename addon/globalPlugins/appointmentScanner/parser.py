# addon/globalPlugins/appointmentScanner/parser.py
import re
from datetime import datetime

def find_appointment_details(text):
    """
    Parses text to find appointment details using regular expressions.
    Returns a dictionary with subject, start_time, and end_time.
    """
    if not text:
        return None

    details = {
        "subject": None,
        "start_time": None,
        "end_time": None,
        "location": None # Not implemented yet
    }

    # Simple subject extraction (e.g., "Subject: ...")
    subject_match = re.search(r"Subject: (.*)", text, re.IGNORECASE)
    if subject_match:
        details["subject"] = subject_match.group(1).strip()
    else:
        # Fallback: use the first non-empty line as the subject
        lines = text.strip().split('\n')
        if lines:
            details["subject"] = lines[0].strip()

    # Regex for dates (YYYY-MM-DD, DD.MM.YYYY, MM/DD/YYYY) and times (HH:MM)
    # This is a very basic example.
    date_regex = r"(\d{4}-\d{2}-\d{2})|(\d{2}\.\d{2}\.\d{4})|(\d{2}/\d{2}/\d{4})"
    time_regex = r"(\d{1,2}:\d{2})\s*(AM|PM)?"

    date_match = re.search(date_regex, text)
    time_match = re.search(time_regex, text)

    if date_match and time_match:
        # Re-format date strings to be consistent (YYYY-MM-DD)
        raw_date = date_match.group(0)
        if '.' in raw_date:
            day, month, year = raw_date.split('.')
            date_str = f"{year}-{month}-{day}"
        elif '/' in raw_date:
            month, day, year = raw_date.split('/')
            date_str = f"{year}-{month}-{day}"
        else:
            date_str = raw_date

        time_str = time_match.group(0)
        
        try:
            # Combine date and time into a datetime object
            start_time = datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %I:%M %p")
        except ValueError:
            try:
                start_time = datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M")
            except ValueError:
                start_time = None # Failed to parse

        details["start_time"] = start_time

    # If we found at least a start time, return the details
    if details["start_time"]:
        return details
    
    return None
