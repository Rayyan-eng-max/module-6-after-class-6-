import speech_recognition as sr
import pyttsx3
from googletrans import Translator

engine = pyttsx3.init()
engine.setProperty('rate', 150)

def speak(text):
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

def get_language_choice(prompt):
    print(prompt)
    print("1. English (en)")
    print("2. Hindi (hi)")
    print("3. Tamil (ta)")
    print("4. Telugu (te)")
    print("5. Bengali (bn)")

    choice = input("Enter choice (1-5): ")

    lang_dict = {
        "1": "en",
        "2": "hi",
        "3": "ta",
        "4": "te",
        "5": "bn"
    }

    return lang_dict.get(choice, "en")

def speech_to_text(source_lang):
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print(f"🎤 Speak now in {source_lang}...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        print("🔍 Recognizing...")
        text = recognizer.recognize_google(audio, language=source_lang)
        print(f"You said: {text}")
        return text

    except sr.UnknownValueError:
        speak("Sorry, I could not understand.")
    except sr.RequestError:
        speak("Network error. Please check internet.")

    return ""

def translate_text(text, target_lang):
    try:
        translator = Translator()
        translation = translator.translate(text, dest=target_lang)
        print(f"🌍 Translated: {translation.text}")
        return translation.text

    except Exception as e:
        print(f"Translation error: {e}")
        speak("Translation failed.")
        return ""

def main():
    speak("Welcome to real time translator")

    source_lang = get_language_choice("Select SOURCE language:")
    target_lang = get_language_choice("Select TARGET language:")

    while True:
        text = speech_to_text(source_lang)

        if text:
            if "exit" in text.lower() or "stop" in text.lower():
                speak("Stopping translator. Goodbye!")
                break

            translated = translate_text(text, target_lang)

            if translated:
                speak(translated)

if __name__ == "__main__":
    main()