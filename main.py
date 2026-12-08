import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
from openai import OpenAI
from getpass import getpass

api_key = getpass("Enter your OpenAI API key: ")
client = OpenAI(api_key=api_key)
recognizer = sr.Recognizer()
recognizer.pause_threshold = 0.5
recognizer.dynamic_energy_threshold = True

engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def askAI(command):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": command}
        ]
    )

    answer = response.choices[0].message.content
    speak(answer)
def processCommand(c):
    c = c.lower()
    if "open google" in c:
        webbrowser.open("https://google.com")
    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")
    elif "open facebook" in c:
        webbrowser.open("https://facebook.com")
    elif "open instagram" in c:
        webbrowser.open("https://instagram.com")
    elif "open linkedin" in c:
        webbrowser.open("https://linkedin.com")
    elif "open github" in c:
        webbrowser.open("https://github.com")
    elif c.startswith("play"):
        song = c.replace("play ", "", 1).strip()
        if song in musicLibrary.music:
            link = musicLibrary.music[song]
            webbrowser.open(link)
        else:
            speak("Sorry, I could not find that song")
    elif "news" in c.lower():
        webbrowser.open("https://www.youtube.com/watch?v=jy8CBpgDQvY")
    else:
        # Let Openai handle the request
        askAI(c)
        
if __name__ == "__main__":
    speak("Initializing Jarvis")
    with sr.Microphone() as source:
        print("Adjusting microphone...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        while True:
            print("Listening for Jarvis...")
            try:
                audio = recognizer.listen(
                    source,
                    timeout=3,
                    phrase_time_limit=2
                )
                word = recognizer.recognize_google(audio)
                print("You said:", word)
                if "jarvis" in word.lower():
                    speak("Yes sir")
                    print("Jarvis Active...")
                    audio = recognizer.listen(
                        source,
                        timeout=5,
                        phrase_time_limit=5
                    )
                    command = recognizer.recognize_google(audio)
                    print("Command:", command)
                    processCommand(command)
            except sr.WaitTimeoutError:
                continue
            except sr.UnknownValueError:
                print("Could not understand audio")
            except sr.RequestError as e:
                print("Google API error:", e)
            except Exception as e:
                print("Error:", e)
