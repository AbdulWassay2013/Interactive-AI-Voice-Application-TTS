import speech_recognition as sr
from googletrans import Translator
from gtts import gTTS
from playsound import playsound
import os
from pydub import AudioSegment
import sounddevice as sd
import tempfile
from scipy.io.wavfile import read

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
        translation = translator.translate(text, dest=target_lang)
        print("Translated Text")
        print(translation.text)
        return translation.text
    except:
        print("Translation Error")
        return ""           
def display():
    languages = {
        "1": ("hindi", "hi"),
        "2": ("french", "fr"),
        "3": ("spanish", "es"),
        "4": ("german", "de"),

    }
    print("Available languages")
    for key, (name, code) in languages.items():
        print(f"{key}.{name}({code})")
    choice = input("Enter your choice: ")
    if choice in languages:
        return languages[choice][1]
    print("Invalid choice")
    return "hi"
def main():
    print("="*50)
    print("Speech Translator")
    print("="*50)
    target_language = display()
    original_text = speech_to_text()
    if not original_text:
        return
    translated_text = translate_text(original_text, target_language)
    if not translated_text:
        return
    print("Speaking Translation")
    speak(translated_text, lang=target_language)
    print("Done")
main()