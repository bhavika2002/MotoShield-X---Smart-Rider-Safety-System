import pyttsx3
import threading

engine = pyttsx3.init()
engine.setProperty('rate', 140)   # slow = more clear
engine.setProperty('volume', 1.0)

is_speaking = False

def _speak_thread(text):
    global is_speaking
    is_speaking = True

    engine.stop()   # stop previous speech (IMPORTANT)
    engine.say(text)
    engine.runAndWait()

    is_speaking = False

def speak(text):
    global is_speaking

    # if already speaking → skip (no overlap)
    if is_speaking:
        return

    t = threading.Thread(target=_speak_thread, args=(text,))
    t.start()