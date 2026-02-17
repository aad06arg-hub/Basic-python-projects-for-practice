# ___________________________________ALARM PROJECT___________________________________
import time, datetime       #importing modules
import pygame               #used for playing the alarm music

def set_alarm(alarm_time):
    print(f"Alarm Time is set to {alarm_time}")
    sound_file = "wakeupsound.mp3"

    is_running = True

    while is_running:
        current_time = datetime.datetime.now().strftime("%H:%M:%S") #current time
        print(current_time)

        if current_time == alarm_time:  #comparing both time's. If equal, print wake up and play music
            print("Wake up!")

            pygame.mixer.init()           #initializing the module
            pygame.mixer.music.load(sound_file)         #loading the music file
            pygame.mixer.music.play()                   #playing the music file

            while pygame.mixer.music.get_busy():          # until the music plays the program will not stop from running.
                time.sleep(1)

            is_running = False          # stop condition for while.

        time.sleep(1)     # until the condition is met, the time displays on the output screen for every 1s.

alarm_time = input("Enter Alarm Time (HH:MM:SS): ")
set_alarm(alarm_time)


