import os
import webbrowser
import subprocess

# ==========================
# APP PATH DATABASE
# ==========================

APPS = {

    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",

    "edge": r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",

    "vscode": r"C:\Users\%USERNAME%\AppData\Local\Programs\Microsoft VS Code\Code.exe",

    "notepad": "notepad.exe",

    "calculator": "calc.exe",

    "cmd": "cmd.exe",

    "explorer": "explorer.exe",

    "task manager": "taskmgr.exe",

    "paint": "mspaint.exe"

}

# ==========================
# WEBSITE DATABASE
# ==========================

WEBSITES = {

    "youtube": "https://youtube.com",

    "google": "https://google.com",

    "github": "https://github.com",

    "whatsapp": "https://web.whatsapp.com",

    "chatgpt": "https://chat.openai.com",

    "spotify": "https://open.spotify.com"

}

# ==========================
# OPEN APP FUNCTION
# ==========================

def open_app(command):

    command = command.lower()

    # open local apps
    for app in APPS:

        if app in command:

            path = APPS[app]

            path = os.path.expandvars(path)

            try:

                subprocess.Popen(path)

                return f"Opening {app}"

            except:

                return f"Could not open {app}"


    # open websites
    for site in WEBSITES:

        if site in command:

            webbrowser.open(WEBSITES[site])

            return f"Opening {site}"


    # custom open command
    if "open" in command:

        app_name = command.replace("open","").strip()

        try:

            subprocess.Popen(app_name)

            return f"Opening {app_name}"

        except:

            return "App not found"


    return "Command not recognized"