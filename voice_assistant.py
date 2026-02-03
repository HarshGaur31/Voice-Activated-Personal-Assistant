import speech_recognition as sr
import pyttsx3
import requests
import datetime

# =====================
# CONFIGURATION
# =====================
WEATHER_API_KEY = "135518290988fd104d3bf4dae27c3adc"
NEWS_API_KEY = "8de2723bb3a0462cab703e72e04d134e"
CITY = "Delhi"

# =====================
# TEXT TO SPEECH
# =====================
engine = pyttsx3.init()
engine.setProperty('rate', 160)

def speak(text):
    engine.say(text)
    engine.runAndWait()

# =====================
# SPEECH TO TEXT
# =====================
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        return ""

# =====================
# WEATHER FUNCTION
# =====================
def get_weather():
    url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={WEATHER_API_KEY}&units=metric"
    data = requests.get(url).json()

    if data["cod"] == 200:
        temp = data["main"]["temp"]
        desc = data["weather"][0]["description"]
        speak(f"The temperature in {CITY} is {temp} degree Celsius with {desc}")
    else:
        speak("Sorry, I couldn't fetch the weather.")

# =====================
# NEWS FUNCTION
# =====================
def get_news():
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={NEWS_API_KEY}"
    data = requests.get(url).json()

    speak("Here are the top news headlines")

    for i, article in enumerate(data["articles"][:3]):
        speak(article["title"])

# =====================
# REMINDER FUNCTION
# =====================
def set_reminder():
    speak("What should I remind you about?")
    reminder = listen()
    speak("Reminder set successfully")
    print("🔔 Reminder:", reminder)

# =====================
# MAIN ASSISTANT LOOP
# =====================
def assistant():
    speak("Hello, I am your personal assistant")

    while True:
        command = listen()

        if "weather" in command:
            get_weather()

        elif "news" in command:
            get_news()

        elif "reminder" in command:
            set_reminder()

        elif "time" in command:
            time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {time}")

        elif "exit" in command or "stop" in command:
            speak("Goodbye!")
            break

# =====================
# RUN PROGRAM
# =====================
assistant()
