# addon/globalPlugins/appointmentScanner/__init__.py

import globalPluginHandler
import scriptHandler
import ui
from . import email_clients
from . import parser
from . import calendar

class GlobalPlugin(globalPluginHandler.GlobalPlugin):

    def script_scanEmailForAppointment(self, gesture):
        ui.message("Scanning email for appointments...")
        
        # 1. Get email text
        email_text = email_clients.get_email_text()
        if not email_text:
            ui.message("Could not retrieve email content.")
            return
            
        # 2. Parse for appointment details
        appointment_details = parser.find_appointment_details(email_text)
        if not appointment_details:
            ui.message("No appointment details found in the email.")
            return

        ui.message(f"Found appointment: {appointment_details.get('subject')}")

        # 3. Create the .ics file
        file_path = calendar.create_ics_file(appointment_details)
        if not file_path:
            ui.message("Failed to create the calendar file.")
            return
            
        # 4. Announce success
        ui.message(f"Appointment file created and saved to {file_path}")

    __gestures = {
        "kb:NVDA+alt+a": "scanEmailForAppointment",
    }
