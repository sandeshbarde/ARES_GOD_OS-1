import os
import webbrowser

def automation(command):

    if "open youtube" in command:
        webbrowser.open("https://youtube.com")
        return "Opening YouTube"

    if "open chrome" in command:
        os.system("start chrome")

    if "shutdown pc" in command:
        os.system("shutdown /s /t 5")

    return "Task done"