import datetime
import webbrowser
import wikipedia
import pywhatkit
import os
from speech_engine import speak

def execute_command(command):

    if "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {current_time}")

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google")

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")

    elif "search" in command:
        query = command.replace("search", "")
        pywhatkit.search(query)
        speak(f"Searching for {query}")

    elif "wikipedia" in command:
        query = command.replace("wikipedia", "")
        try:
            result = wikipedia.summary(query, sentences=2)
            speak(result)
        except:
            speak("Sorry, I could not find anything on Wikipedia.")

    elif "open notepad" in command:
        os.system("notepad")
        speak("Opening Notepad")

    elif "open chrome" in command:
        os.system("start chrome")
        speak("Opening Chrome")

    elif "exit" in command or "stop" in command:
        speak("Goodbye!")
        return False

    else:
        speak("Command not recognized. Please try again.")

    return True