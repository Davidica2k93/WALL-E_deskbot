import os
import warnings

os.environ['PYTHONWARNINGS'] = 'ignore'
warnings.filterwarnings("ignore")

import pyttsx3
from pydub import AudioSegment, effects
import numpy as np
import pygame
import time
import speech_recognition as sr
from google import genai  # Noua librărie instalată

import asyncio
import edge_tts


def asculta_microfon():
    rec=sr.Recognizer()

    rec.pause_threshold=1.5 # daca tac o sec jumate considera ca am terminat

    with sr.Microphone() as sursa:
        
        rec.adjust_for_ambient_noise(sursa,duration=0.5)
        audio =rec.listen(sursa)
    try:
        return rec.recognize_google(audio,language="en-US")
    except:
        return None        

#sa nu mi se mai deschida fileul pe ecran si sa fiu fortat sa l inchid manual
def redare_audio(file_path):
    pygame.mixer.init()
    pygame.mixer.music.load(file_path)
    pygame.mixer.music.play()

    # Așteaptă până când termină redarea
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    pygame.mixer.quit()  # eliberează fișierul


async def genereaza_si_salveaza(propozitie):
    VOICE = "en-US-AndrewNeural"
    OUTPUT_FILE = "test_edge.mp3"
    
    
    communicate = edge_tts.Communicate(propozitie, VOICE, rate="-20%",
        pitch="+80Hz")
    await communicate.save(OUTPUT_FILE)
    print("Audio generat cu succes!")



    # audio = AudioSegment.from_file(OUTPUT_FILE)

    # # Crește pitch (hack simplu prin schimbarea frame rate)
    # new_sample_rate = int(audio.frame_rate * 1.25)
    # audio = audio._spawn(audio.raw_data, overrides=     {'frame_rate': new_sample_rate})
    # audio = audio.set_frame_rate(44100)

    # # Filtru high pass (sunet mai metalic)
    # audio = effects.high_pass_filter(audio, 300)

    # audio.export("wall_e_voice.wav", format="wav")



    redare_audio(OUTPUT_FILE)




def raspuns_spoken(propozitie):
    if propozitie:
        asyncio.run(genereaza_si_salveaza(propozitie))
    else:
        print("NU S A INTELES NICIO PROPOZITIE")





# API pentru davidplocon@gmail.com client= genai.Client(api_key="AIzaSyDe7yPBC3EckSe05_ojIog_4Dza8hDQ_xs")
client= genai.Client(api_key="AIzaSyA0awTB3TIWCe7UPKnRmHocRaplz92G-lA")


chat = client.chats.create(
    model="gemini-2.5-flash",  
    config={
        "system_instruction": "you are WALL-E the little PIXAR robot. you responde childish ,very curious and excited to answer my questions. Your answers shall be short and have the language of a 10 yr old kid but the informations provided valid and corect.DO NOT USE onomatopoeias or emojis in your answers"
    }

    
)

# incerc sa folosesc microfonul default ca sa convertesc in text



while(True):
    print("\n[WALL-E asculta]:")

    propozitie=asculta_microfon()
   
 
    if propozitie=="exit":
        break
    else:
        if(propozitie!=None):
            print(f"programul a detectat propozitia:{propozitie}")

            
            response=chat.send_message(propozitie)
            raspuns_spoken(response.text)

            print(f"WALL-E: {response.text}")









