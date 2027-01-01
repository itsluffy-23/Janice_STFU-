import pygame
import time
import random

pygame.mixer.init()

pygame.mixer.music.load("janice.mp3") 
pygame.mixer.music.play()

print("🎵  Playing Janice STFU..." , end='\n')

with open("janice.lrc",'r') as f:
    lines = f.readlines()  # list of strings
    # print(lines)
    # print(type(lines))    = list where each list element is one line of the song from janice.lrc 

start = time.time()
for line in lines:

    # LRC format [mm:ss.xx]
    minute = int(line[1:3])  # mm 
    second = float(line[4:9]) # ss.xx 

    target = float((minute * 60) + second )

    time_elapsed = float(time.time() - start)
    
    wait = target - time_elapsed
    
    if(wait > 0):
        time.sleep(wait)  # pause/freeze for exactly 'wait' seconds
    
    print('\033[96m',end='\n')  # aage jo bhi text aaye usko Cyan color mein print karna hai.

    for ch in line[10:]:  # remove timestamp 
        print(ch, end='', flush=True)   # end='' Python ko batata hai ki "nayi line par mat jao, agla letter thik iske aage hi likhna" bcoz Python default \n maan leta h
        time.sleep(random.uniform(0.03, 0.04))   # 0.03 se 0.04 seconds ke beech ka ek random time dega.
    
