import speech_recognition as sr
import pyttsx3
from googletrans import Translator
from langdetect import detect
import datetime

# Initialize TTS
engine = pyttsx3.init()
engine.setProperty('rate', 150)

translator = Translator()

LANGUAGES = {
    "en": "English",
    "hi": "Hindi",
    "ta": "Tamil",
    "te": "Telugu",
    "bn": "Bengali",
    "mr": "Marathi",
    "gu": "Gujarati",
    "ml": "Malayalam",
    "pa": "Punjabi",
    "fr": "French",
    "es": "Spanish"
}

def speak(text):
    engine.say(text)
    engine.runAndWait()

def show_languages():
    print("\nAvailable Languages:")
    for code, name in LANGUAGES.items():
        print(f"{code} : {name}")

def get_language(prompt):
    show_languages()
    lang = input(prompt).lower()
    return lang if lang in LANGUAGES else "en"

def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n🎤 Speak now...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print(f"🗣 You said: {text}")
        return text
    except sr.UnknownValueError:
        print("❌ Speech not understood.")
        return None
    except sr.RequestError:
        print("❌ Speech service error.")
        return None

def translate_text(text, target_lang):
    translation = translator.translate(text, dest=target_lang)
    return translation.text

def save_translation(original, translated):
    filename = f"translation_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"Original:\n{original}\n\nTranslated:\n{translated}")
    print(f"💾 Saved to {filename}")

def main():
    print("🌍 Speech Language Translator")

    source_lang = get_language("Select source language code (or press Enter for auto-detect): ")
    target_lang = get_language("Select target language code: ")

    while True:
        text = speech_to_text()
        if text:
            detected_lang = detect(text)
            print(f"🔍 Detected Language: {LANGUAGES.get(detected_lang, detected_lang)}")

            translated = translate_text(text, target_lang)
            print(f"🌐 Translated Text: {translated}")

            speak(translated)

            save_choice = input("\nDo you want to save the translation? (y/n): ").lower()
            if save_choice == "y":
                save_translation(text, translated)
            break
        else:
            retry = input("Try again? (y/n): ").lower()
            if retry != "y":
                break

if __name__ == "__main__":
    main()
