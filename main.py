import speech_recognition as sr
import webbrowser
import pyttsx3
import urllib.parse



engine=pyttsx3.init()
def speak(text):
    engine.say(text)
    engine.runAndWait()

def processcommand(c):
    if "open google" in c.lower():
        speak("Opening google")
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        speak("Opening facebook")
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        speak("Opening youtube")
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        speak("Opening Linkedin")
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().replace("play", "").strip() 
        speak(f"Searching for {song} on YouTube")
        search_query = f"https://www.youtube.com/results?search_query={urllib.parse.quote(song)}"
        webbrowser.open(search_query)



if __name__=="__main__":
    speak("Initializing Jarvis.....")

    while True:
        r=sr.Recognizer()
        try:
                with sr.Microphone() as source:
                    print("Listening...")
                    audio = r.listen(source, timeout=3, phrase_time_limit=3)
                word = r.recognize_google(audio)
                if(word.lower() == "jarvis"):
                    speak("Ya")
                    with sr.Microphone() as source:
                        print("Jarvis Active...")
                        audio = r.listen(source)
                        command = r.recognize_google(audio)
                        processcommand(command)
                        
        except Exception as e:
            print("Error; {0}".format(e))