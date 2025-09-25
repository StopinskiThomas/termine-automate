# addon/globalPlugins/appointmentScanner/calendar.py
import os
import uuid
from datetime import datetime, timedelta

def create_ics_file(appointment_details):
    """
    Creates an .ics file from appointment details by manually building the string.
    Saves the file in the user's Documents folder.
    Returns the path to the created file.
    """
    if not appointment_details or not appointment_details.get("start_time"):
        return None

    # --- Get details ---
    start_time = appointment_details["start_time"]
    # If no end time, default to 1 hour after start time
    end_time = appointment_details.get("end_time") or start_time + timedelta(hours=1)
    subject = appointment_details.get("subject") or "Appointment"
    location = appointment_details.get("location") or ""
    
    # --- Format for ICS ---
    # ICS format requires UTC time, so we format it as YYYYMMDDTHHMMSSZ
    utc_format = "%Y%m%dT%H%M%SZ"
    start_time_ics = start_time.strftime(utc_format)
    end_time_ics = end_time.strftime(utc_format)
    # DTSTAMP is when the event was created
    timestamp_ics = datetime.utcnow().strftime(utc_format)

    # --- Build the .ics string ---
    ics_content = f"""BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//Gemini Appointment Scanner//EN
BEGIN:VEVENT
UID:{uuid.uuid4()}
DTSTAMP:{timestamp_ics}
DTSTART:{start_time_ics}
DTEND:{end_time_ics}
SUMMARY:{subject}
LOCATION:{location}
END:VEVENT
END:VCALENDAR"""

    # --- Save the file ---
    try:
        # Find the user's Documents folder
        docs_path = os.path.join(os.path.expanduser('~'), 'Documents')
        if not os.path.exists(docs_path):
            # Fallback to home directory if Documents doesn't exist
            docs_path = os.path.expanduser('~')
        
        # Sanitize subject for use as a filename
        safe_filename = "".join(c for c in subject if c.isalnum() or c in (' ', '-')).rstrip()
        file_path = os.path.join(docs_path, f"{safe_filename}.ics")

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(ics_content)
            
        return file_path
    except Exception as e:
        # In case of file system errors
        return None
