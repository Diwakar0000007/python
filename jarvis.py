import pyttsx3
import speech_recognition as sr
import wikipedia
import datetime
import os
import webbrowser
import pyjokes  # Optional: for jokes!

# Initialize text-to-speech engine
engine = pyttsx3.init()

# Set properties for voice (optional)
engine.setProperty('rate', 150)  # Speed of speech
engine.setProperty('volume', 1)  # Volume (0.0 to 1.0)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio, language="en-US")
        print(f"You said: {query}\n")
        return query.lower()
    except Exception as e:
        print("Sorry, I didn't catch that. Please try again.")
        return None

def wish_user():
    hour = int(datetime.datetime.now().hour)
    if hour < 12:
        speak("Good morning!")
    elif 12 <= hour < 18:
        speak("Good afternoon!")
    else:
        speak("Good evening!")
    
    speak("How can I assist you today?")

def open_website(query):
    if 'google' in query:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    elif 'youtube' in query:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif 'wikipedia' in query:
        speak("Opening Wikipedia")
        webbrowser.open("https://www.wikipedia.org")

def get_wikipedia_info(query):
    speak('Searching Wikipedia...')
    try:
        result = wikipedia.summary(query, sentences=2)
        speak("According to Wikipedia: " + result)
    except wikipedia.exceptions.DisambiguationError as e:
        speak("There are multiple results, which one do you mean?")
        print(e.options)

def tell_joke():
    joke = pyjokes.get_joke()
    speak(joke)


def main():
    wish_user()
    while True:
        query = listen()
        
        if query is None:
            continue

        if 'time' in query:
            time = datetime.datetime.now().strftime("%H:%M")
            speak(f"The current time is {time}")

        elif 'date' in query:
            date = datetime.datetime.now().strftime("%B %d, %Y")
            speak(f"Today's date is {date}")

        elif 'wikipedia' in query:
            speak("What would you like to know about?")
            topic = listen()
            if topic:
                get_wikipedia_info(topic)

        elif 'open' in query:
            open_website(query)

        elif 'joke' in query:
            tell_joke()

        elif 'exit' in query or 'quit' in query:
            speak("Goodbye!")
            break

if __name__ == "__main__":
    main()
