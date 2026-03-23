# =========================
# JARVIS LITE - FULL PROJECT
# =========================
# Install dependencies first:
# pip install speechrecognition pyttsx3 openai

# -------- voice.py --------
import speech_recognition as sr
import pyttsx3

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)
        try:
            command = r.recognize_google(audio)
            print("You said:", command)
            return command.lower()
        except:
            return ""


# -------- tasks.py --------
import webbrowser
import datetime
import os


def perform_task(command):
    if "open youtube" in command:
        webbrowser.open("https://youtube.com")
        return "Opening YouTube"

    elif "open google" in command:
        webbrowser.open("https://google.com")
        return "Opening Google"

    elif "time" in command:
        return datetime.datetime.now().strftime("%H:%M")

    elif "open vscode" in command:
        os.system("code")
        return "Opening VS Code"

    elif "open chrome" in command:
        os.system("start chrome")
        return "Opening Chrome"

    return None


# -------- brain.py --------
import openai

# ADD YOUR OPENAI KEY HERE
openai.api_key = "YOUR_API_KEY"


def ask_ai(prompt):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except:
        return "Sorry, AI not available"


# -------- memory.py --------
import json

MEMORY_FILE = "memory.json"


def load_memory():
    try:
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    except:
        return {}


def save_memory(data):
    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f)


def remember(key, value):
    data = load_memory()
    data[key] = value
    save_memory(data)


def recall(key):
    return load_memory().get(key, None)


# -------- main.py --------
from voice import speak, listen
from tasks import perform_task
from brain import ask_ai
from memory import remember, recall


def main():
    speak("Hello, I am Jarvis. How can I help you?")

    while True:
        command = listen()

        if command == "":
            continue

        if "exit" in command or "bye" in command:
            speak("Goodbye!")
            break

        # Memory feature
        if "my name is" in command:
            name = command.split("my name is")[-1].strip()
            remember("name", name)
            speak(f"Nice to meet you {name}")
            continue

        if "what is my name" in command:
            name = recall("name")
            if name:
                speak(f"Your name is {name}")
            else:
                speak("I don't know your name yet")
            continue

        # Tasks
        task_response = perform_task(command)
        if task_response:
            speak(task_response)
            continue

        # AI fallback
        response = ask_ai(command)
        speak(response)


if __name__ == "__main__":
    main()


# -------- memory.json --------
# {}


# -------- requirements.txt --------
# speechrecognition
# pyttsx3
# openai
