from speech.listen import listen
from speech.speak import speak

from brain.general_ai import ask_general
from brain.realtime_ai import realtime_search
from brain.automation_ai import automation

from speech.wake_word import detect_wake_word

while True:

    text = listen()

    if detect_wake_word(text):

        speak("Yes, I am listening")

        command = listen()

        if "weather" in command or "news" in command:
            answer = realtime_search(command)

        elif "open" in command or "shutdown" in command:
            answer = automation(command)

        else:
            answer = ask_general(command)

        speak(answer)