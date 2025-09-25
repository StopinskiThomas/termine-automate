# addon/globalPlugins/appointmentScanner/email_clients.py
import api
import appModuleHandler

def get_email_text():
    """
    Gets the text of the currently open email by checking the foreground
    application and attempting to extract text from the focused object.
    """
    focus = api.getFocusObject()
    app_module = focus.appModule
    app_name = app_module.appName.lower() if app_module else ""

    text = ""
    if "outlook" in app_name:
        # Basic approach for Outlook: Get text from the focus object.
        # This will likely need to be refined by walking the object tree.
        text = focus.value
    elif "thunderbird" in app_name:
        # Basic approach for Thunderbird.
        text = focus.value
    else:
        # Fallback for other applications, might get the whole window text
        text = focus.value

    if not text:
        # If focus.value is empty, try the name property as a fallback
        text = focus.name

    return text
