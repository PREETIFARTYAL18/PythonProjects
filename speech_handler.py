import speech_recognition as sr
import pyttsx3
import logging

logger = logging.getLogger(__name__)

class SpeechHandler:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.engine = pyttsx3.init()
        self.configure_voice()

    def configure_voice(self):
        voices = self.engine.getProperty('voices')
        self.engine.setProperty('voice', voices[0].id)  # Index 0 for male voice, 1 for female
        self.engine.setProperty('rate', 150)  # Speaking rate
        self.engine.setProperty('volume', 1.0)  # Volume (0.0 to 1.0)

    def listen(self):
        with sr.Microphone() as source:
            logger.info("Listening...")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = self.recognizer.listen(source)
        return audio

    def recognize_speech(self, audio):
        try:
            text = self.recognizer.recognize_google(audio)
            logger.info(f"Recognized: {text}")
            return text.lower()
        except sr.UnknownValueError:
            logger.warning("Speech not understood")
            return None
        except sr.RequestError as e:
            logger.error(f"Could not request results from Google Speech Recognition service; {e}")
            return None

    def speak(self, text):
        logger.info(f"Speaking: {text}")
        self.engine.say(text)
        self.engine.runAndWait()

    def change_voice(self, voice_index):
        voices = self.engine.getProperty('voices')
        if 0 <= voice_index < len(voices):
            self.engine.setProperty('voice', voices[voice_index].id)
            logger.info(f"Changed voice to index {voice_index}")
            return True
        else:
            logger.warning(f"Invalid voice index: {voice_index}")
            return False

    def set_rate(self, rate):
        self.engine.setProperty('rate', rate)
        logger.info(f"Changed speech rate to {rate}")

    def set_volume(self, volume):
        if 0.0 <= volume <= 1.0:
            self.engine.setProperty('volume', volume)
            logger.info(f"Changed volume to {volume}")
            return True
        else:
            logger.warning(f"Invalid volume value: {volume}")
            return False 
