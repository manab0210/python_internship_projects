import speech_recognition as sr
import pyttsx3
import requests
import datetime
import webbrowser
import time


def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 180) 
    engine.setProperty('volume', 1.0)
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\nListening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            print("Recognizing...")
            query = recognizer.recognize_google(audio, language='en-in')
            print(f"User said: {query}")
            return query.lower()
        except sr.WaitTimeoutError:
            return "none"
        except Exception:
            return "none"

def get_weather(city):
    api_key = "your weather api key here" 
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    
    try:
        response = requests.get(url)
        data = response.json()
        print(f"Weather API response: {data}") 
        if response.status_code == 200:
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"]
            speak(f"The temperature in {city} is {temp} degrees Celsius with {desc}.")
        elif response.status_code == 401:
            speak("My weather API key is either invalid or not activated yet. Please check back in an hour.")
        else:
            speak(f"I couldn't find weather details for {city}. Please make sure the city name is correct.")
    except Exception:
        speak("I am having trouble connecting to the weather service right now.")

def run_assistant():
    speak("System initialized. I am listening.")
    
    while True:
        query = listen()
        if query == "none":
            continue
        if 'weather' in query:
            speak("Which city would you like to check?")
            city = listen()
            if city != "none":
                get_weather(city)
            else:
                speak("I didn't hear a city name, so I couldn't fetch the weather.")

        elif 'time' in query:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The current time is {current_time}.")

        elif 'news' in query:
            speak("Opening Google News for the latest headlines.")
            webbrowser.open("https://news.google.com")

        elif 'search' in query:
            speak("What should I search for?")
            search_query = listen()
            if search_query != "none":
                speak(f"Searching for {search_query} on Google.")
                webbrowser.open(f"https://www.google.com/search?q={search_query}")
        
        elif 'stop' in query or 'exit' in query or 'bye' in query:
            speak("Goodbye! Have a great day.")
            break

        else:
            speak(f"I heard you say '{query}', but I don't have a command for that yet.")
            speak("How else can I help you?")

if __name__ == "__main__":
    run_assistant()