import pyttsx3
import threading
import speech_recognition as sr

def hablar(texto):
    def run():
        engine = pyttsx3.init()
        engine.say(texto)
        engine.runAndWait()
    threading.Thread(target=run).start()

def escuchar_comando():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Escuchando...")
        audio = r.listen(source)
        try:
            texto = r.recognize_google(audio, language="es-ES")
            return texto.lower()
        except:
            return ""
