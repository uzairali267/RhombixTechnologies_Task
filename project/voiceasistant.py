import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes
import os
import webbrowser


engine = pyttsx3.init()
engine.setProperty('rate', 150)  
engine.setProperty('volume', 1.0)  # Max volume
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  


def speak(text):
    engine.say(text)
    engine.runAndWait()


def take_command():
    listener = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        audio = listener.listen(source)
    try:
        command = listener.recognize_google(audio)
        command = command.lower()
        print(f"👤 You said: {command}")
        return command
    except sr.UnknownValueError:
        speak("Sorry, I didn't understand. Please repeat.")
        return ""
    except sr.RequestError:
        speak("Sorry, I'm offline.")
        return ""


def run_assistant():
    command = take_command()

    if "play" in command:
        song = command.replace("play", "")
        speak(f"Playing {song}")
        pywhatkit.playonyt(song)

    elif "time" in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        speak(f"The time is {time}")

    elif "date" in command:
        date = datetime.datetime.now().strftime('%B %d, %Y')
        speak(f"Today's date is {date}")

    elif "who is" in command:
        person = command.replace("who is", "")
        info = wikipedia.summary(person, 1)
        speak(info)

    elif "joke" in command:
        speak(pyjokes.get_joke())

    elif "open notepad" in command:
        os.system("notepad.exe")

    elif "open" in command:  
        sites = {
            "youtube": "https://www.youtube.com",
            "google": "https://www.google.com",
            "gmail": "https://mail.google.com",
            "facebook": "https://www.facebook.com",
            "twitter": "https://twitter.com",
            "instagram": "https://www.instagram.com",
            "github": "https://github.com"
        }
        site_name = command.replace("open", "").strip()
        if site_name in sites:
            speak(f"Opening {site_name}")
            webbrowser.open(sites[site_name])
        else:
            speak(f"Sorry, I don't have {site_name} in my list.")

    elif "exit" in command or "bye" in command:
        speak("Goodbye!")
        exit()

    else:
        speak("Sorry, I didn't get that. Can you try again?")


if __name__ == "__main__":
    speak("Hello, I am your assistant. How can I help you today?")
    while True:
        run_assistant()