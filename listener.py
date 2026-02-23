import speech_recognition as sr
from speech_engine import speak

def take_command():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)

        try:
            audio = r.listen(source, timeout=5)
            command = r.recognize_google(audio)
            print("You said:", command)
            return command.lower()

        except sr.WaitTimeoutError:
            print("Listening timed out")
            return ""

        except sr.UnknownValueError:
            speak("Sorry, I did not understand that.")
            return ""

        except sr.RequestError:
            speak("Network error. Please check your internet.")
            return ""