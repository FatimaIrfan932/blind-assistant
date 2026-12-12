import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 150) # bolne ki speed

def bolo(text):
    print("BOL RAHA HAI:", text)
    engine.say(text)
    engine.runAndWait()

bolo("Samne kursi hai")
bolo("Samne bottle hai")
bolo("Hello, I am Blind Assistant")