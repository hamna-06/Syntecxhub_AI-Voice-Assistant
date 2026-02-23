from speech_engine import speak
from listener import take_command
from commands import execute_command

def main():
    speak("Hello, I am your personal voice assistant.")

    running = True

    while running:
        command = take_command()

        if command:
            running = execute_command(command)

if __name__ == "__main__":
    main()