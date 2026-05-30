import speech_recognition as sr
from googletrans import Translator
from gtts import gTTS
from playsound import playsound
import os

def speak(text, lang="en"):
    filename = "speech.mp3"
    tts = gTTS(text=text, lang=lang)
    tts.save(filename)
    playsound(filename)
    os.remove(filename)
def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Please Speak now In English")
        recognizer.adjust_for_ambient_noise(source,duration=1)        
        audio = recognizer.listen(source)
    try:
        print("Recognizing...")
        text = recognizer.recognize_google(audio,lang="en-US")
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
        return ""
    except sr.RequestError as e:
        print("API Error")
        return ""
def translate_text(text,target_lang):
    try:
        translator = Translator()
        translation = translator.Translate(text,dest=target_lang)
