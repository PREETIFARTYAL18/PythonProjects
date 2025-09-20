import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import subprocess
import requests
import json
from googletrans import Translator
import os 
import time
from concurrent.futures import ThreadPoolExecutor

# Initialize components
recognizer = sr.Recognizer()
tts_engine = pyttsx3.init()

# API Keys - In production, use environment variables or secret management
WEATHER_API_KEY = '4754e45f4089be99257ccc4b13a1b5bb'
WOLFRAM_API_KEY = '77d54438bc92b77dba9ea3150d4db1db'

# Cache for weather data (simple in-memory cache)
weather_cache = {}
CACHE_EXPIRY = 300  # 5 minutes in seconds

# Indian cities and states database
INDIAN_CITIES = {
    'delhi': {'state': 'Delhi', 'lat': 28.6139, 'lon': 77.2090},
    'mumbai': {'state': 'Maharashtra', 'lat': 19.0760, 'lon': 72.8777},
    'bangalore': {'state': 'Karnataka', 'lat': 12.9716, 'lon': 77.5946},
    # Add more cities as needed
}

# Thread pool for concurrent operations
executor = ThreadPoolExecutor(max_workers=4)

def speak(text):
    """Improved speech output with threading"""
    def _speak():
        print(f"PyAssistant: {text}")
        tts_engine.say(text)
        tts_engine.runAndWait()
    
    executor.submit(_speak)

def listen():
    """Enhanced listening with timeout"""
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
            command = recognizer.recognize_google(audio)
            print(f"User: {command}\n")
            return command.lower()
        except sr.WaitTimeoutError:
            return ""
        except sr.UnknownValueError:
            speak("Sorry, I didn't understand that.")
            return ""
        except sr.RequestError:
            speak("Sorry, my speech service is unavailable.")
            return ""

def get_real_time_weather(city):
    """Enhanced weather function with caching and fallback"""
    city = city.lower()
    
    # Check cache first
    if city in weather_cache:
        cached_data = weather_cache[city]
        if time.time() - cached_data['timestamp'] < CACHE_EXPIRY:
            return cached_data['data']
    
    # Get coordinates if available
    coords = INDIAN_CITIES.get(city, {})
    
    try:
        if coords:
            # Use coordinates for more accurate results
            url = (f"http://api.openweathermap.org/data/2.5/weather?"
                  f"lat={coords['lat']}&lon={coords['lon']}"
                  f"&appid={WEATHER_API_KEY}&units=metric")
        else:
            # Fallback to city name
            url = (f"http://api.openweathermap.org/data/2.5/weather?"
                  f"q={city},in&appid={WEATHER_API_KEY}&units=metric")
        
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        
        weather_data = response.json()
        
        # Extract relevant data
        temp = weather_data['main']['temp']
        description = weather_data['weather'][0]['description']
        humidity = weather_data['main']['humidity']
        feels_like = weather_data['main']['feels_like']
        wind_speed = weather_data['wind']['speed']
        
        # Get state if known
        state = coords.get('state', 'India')
        
        weather_info = {
            'city': city.capitalize(),
            'state': state,
            'temp': temp,
            'feels_like': feels_like,
            'description': description,
            'humidity': humidity,
            'wind_speed': wind_speed,
            'timestamp': time.time()
        }
        
        # Update cache
        weather_cache[city] = {
            'data': weather_info,
            'timestamp': time.time()
        }
        
        return weather_info
        
    except requests.exceptions.RequestException as e:
        print(f"Weather API error: {e}")
        return None

def format_weather_response(weather_data):
    """Format weather data into natural language response"""
    if not weather_data:
        return "Sorry, I couldn't retrieve the weather information."
    
    response = (f"Currently in {weather_data['city']}, {weather_data['state']}, "
               f"the temperature is {weather_data['temp']:.1f}°C, "
               f"but it feels like {weather_data['feels_like']:.1f}°C. "
               f"The weather is {weather_data['description']} with "
               f"{weather_data['humidity']}% humidity and "
               f"wind speed of {weather_data['wind_speed']} m/s.")
    
    return response

# [Rest of your existing functions remain largely the same, 
# but update the weather handling in handle_command()]

def handle_command(command):
    try:
        if not command:
            return
            
        if "hello" in command:
            speak("Hello! How can I assist you today?")
            
        elif "time" in command:
            tell_time()
            
        elif "date" in command:
            tell_date()
            
        elif "weather in" in command or "weather of" in command:
            city = command.replace("weather in", "").replace("weather of", "").replace("india", "").strip()
            if not city:
                speak("Please specify a city name.")
                return
                
            # Get weather in background thread
            def weather_task():
                weather_data = get_real_time_weather(city)
                if weather_data:
                    response = format_weather_response(weather_data)
                else:
                    response = f"Sorry, I couldn't get weather for {city}."
                speak(response)
                
            executor.submit(weather_task)
            
        # [Rest of your existing command handling]
        
        else:
            speak("I'm not sure how to help with that yet.")
            
    except Exception as e:
        print(f"Error handling command: {e}")
        speak("Sorry, I encountered an error processing your request.")

def main():
    speak("I'm your personal voice assistant. How can I assist you?")
    while True:
        command = listen()
        if not command:
            continue
        if "exit" in command or "quit" in command:
            speak("Goodbye! Have a nice day")
            break
        handle_command(command)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        executor.shutdown()
        print("\nAssistant terminated.")