import speech_recognition as sr
import pyttsx3
import webbrowser
import os
import random
import datetime
import time

r=sr.Recognizer()

def voice(text):
    engine =pyttsx3.init()
    engine .setProperty('rate',150)#speed of text
    engine .say(text)#text
    # print(text)
    engine .runAndWait()#run
    engine.stop()

def talk():
    try:
        with sr.Microphone() as source:
            print("Listening...")
            audio_text=r.listen(source,timeout=5, phrase_time_limit=5)
            try:
                text=r.recognize_google(audio_text,language="en-in")
                print(text)
                print(type(text))
                return text.lower()
            except sr.UnknownValueError:
                print("Sorry, I could not understand")
                return ""
    except Exception as e:
        print('error:',e)
        print('Thank you ')
        return ""
    



sites=[['YouTube','https://www.youtube.com/'],
       ['ChatGpt','https://www.chatgpt.com/'],
       ['wikipedia','https://www.wikipedia.org/'],
       ['whatsapp','https://web.whatsapp.com/'],
       ['gmail','https://mail.google.com/mail/u/0/#inbox'] ]

apps = [
    ["notepad","notepad.exe"],
    ["calculator", "calc.exe"],
    ["paint", "mspaint.exe"],
    ["chrome", r"C:\Program Files\Google\Chrome\Application\chrome.exe"]
]



while True:
    voice('hello Alex here how can i help you ')
    time.sleep(2)
    speaking=talk()
    if not speaking:
        continue
    # speaking=speaking.lower()
    for site in sites:
        if site[0].lower() in speaking:
            webbrowser.open(f'{site[1]}')
            voice(f"Opened the site {site[0]}")
            break
   
    if 'open music' in speaking:
        musicPath=r'C:\Users\Gautami\OneDrive\Desktop\music_player\music'
        songs=os.listdir(musicPath)
        song=random.choice(songs)
        full_path=os.path.join(musicPath,song)
        voice('playing the song')
        os.startfile(full_path)
    
    if 'what is the time' in speaking:
        print('inside the time ')
        current_time =datetime.datetime.now().strftime('%H:%M:%S')
        print(current_time)
        time.sleep(0.5)
        voice(f'The time is {current_time }')
        time.sleep(0.5)

    for app in apps:
        if app[0] in speaking:
            voice(f'opening {app[0]}')
            os.startfile(app[1])
    
    if "exit" in speaking or "stop" in speaking:
        voice("Goodbye!")
        break
