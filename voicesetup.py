import speech_recognition as sr
import sounddevice as sd
import pyttsx3
import webbrowser
import datetime
import os
from google import genai
import streamlit as st

API_KEY = st.secrets["GEMINI_API_KEY"]
# Gemini AI Setup
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

recognizer = sr.Recognizer()
engine = pyttsx3.init()

engine.setProperty('rate', 150)


def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


def listen(duration=5):
    print("Listening...")
    sample_rate = 16000

    data = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype='int16'
    )

    sd.wait()

    audio = sr.AudioData(
        data.flatten().tobytes(),
        sample_rate,
        2
    )

    try:
        text = recognizer.recognize_google(audio)
        print("You said:", text)
        return text.lower()

    except sr.UnknownValueError:
        speak("Sorry, I could not understand.")
        return ""

    except sr.RequestError:
        speak("Internet connection problem.")
        return ""


def ask_gemini(question):
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=question
        )
        return response.text

    except Exception as e:
        print("Gemini Error:", e)
        return "Sorry, I cannot answer right now."


# Start Assistant
speak("Hello Mohsin, I am your personal assistant. How can I help you?")

while True:

    command = listen()

    if "hello" in command:
        speak("Hello! How are you?")

    elif "your name" in command:
        speak("I am your personal AI assistant.")

    elif "how are you" in command:
        speak("I am fine, thank you for asking.")

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak("The current time is " + current_time)

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "exit" in command or "stop" in command:
        speak("Goodbye! Have a nice day.")
        break

    elif command:
        answer = ask_gemini(command)
        speak(answer)