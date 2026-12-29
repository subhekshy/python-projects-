import speech_recognition as srr
import pyttsx3
import datetime
import webbrowser

engine=pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()
    
def listen():
    recognizer=srr.Recognizer()
    with srr.Microphone() as source:
        print("Listening...")
        audio= recognizer.listen(source)
        
    try:
        command= recognizer.recognize_google(audio).lower()
        print("You said:",command)
        return command
    except:
        speak("Sorry, I did not understand.")
        return ""

command=listen()

if "time" in command:
    time_now=datetime.datetime.now().strftime("%I:%M %p")
    speak(f"The time is {time_now}") 
    
elif "open youtube" in command:
    webbrowser.open("https://www.youtube.com/")
    speak("Opening Youtube")
    
elif "open google" in command:
    webbrowser.open("https://www.google.com/")
    speak("Opening google")
    
else:
    speak("Command wasn't recognized.")
    