import pygame
import time
import re
import threading
import sys


pygame.init()


# -------------------------
# FILES
# -------------------------

SONG = "Kalyani.mp3"
LRC = "lyrics.lrc"


pygame.mixer.music.load(SONG)



# -------------------------
# LOAD LYRICS
# -------------------------

lyrics = []


with open(LRC, "r", encoding="utf-8") as file:

    for line in file:

        match = re.match(
            r"\[(\d+):(\d+\.\d+)\](.*)",
            line
        )

        if match:

            minutes = int(match.group(1))
            seconds = float(match.group(2))

            text = match.group(3).strip()


            total_time = (
                minutes * 60 + seconds
            )


            lyrics.append(
                (total_time, text)
            )



# -------------------------
# VARIABLES
# -------------------------

playing = False
paused = False

start_time = 0



# -------------------------
# TYPING EFFECT
# -------------------------

def type_text(text, duration):

    if len(text) == 0:
        return


    speed = duration / len(text)


    # avoid too slow/fast
    speed = max(0.02, min(speed, 0.15))


    for char in text:

        sys.stdout.write(char)

        sys.stdout.flush()

        time.sleep(speed)


    print()



# -------------------------
# LYRICS PLAYER
# -------------------------

def lyric_player():

    global start_time


    index = 0


    while playing:


        if not paused:


            current_time = (
                time.time() - start_time
            )


            if index < len(lyrics):


                lyric_time, text = lyrics[index]


                if current_time >= lyric_time:



                    # find next lyric gap

                    if index + 1 < len(lyrics):

                        next_time = lyrics[index + 1][0]

                        duration = (
                            next_time - lyric_time
                        )

                    else:

                        duration = 3



                    print("\n🎤 ", end="")


                    type_text(
                        text,
                        duration
                    )


                    index += 1



        time.sleep(0.05)




# -------------------------
# CONTROLLER
# -------------------------

print("""
========================
     KALYANI PLAYER
========================

1  Play
2  Pause
3  Resume
4  Stop
5  Volume Up
6  Volume Down
7  Exit

""")


while True:


    cmd = input("Command: ")



    # PLAY

    if cmd == "1":


        if not playing:


            pygame.mixer.music.play()


            playing = True

            paused = False


            start_time = time.time()



            threading.Thread(
                target=lyric_player,
                daemon=True
            ).start()



            print("▶ Playing")





    # PAUSE

    elif cmd == "2":


        pygame.mixer.music.pause()


        paused = True


        print("⏸ Pause")





    # RESUME

    elif cmd == "3":


        pygame.mixer.music.unpause()


        paused = False


        print("▶ Resume")





    # STOP

    elif cmd == "4":


        pygame.mixer.music.stop()


        playing = False


        print("⏹ Stop")





    # VOLUME +

    elif cmd == "5":


        vol = pygame.mixer.music.get_volume()


        vol += 0.1


        pygame.mixer.music.set_volume(
            min(vol,1)
        )


        print(
            "Volume:",
            round(vol,1)
        )





    # VOLUME -

    elif cmd == "6":


        vol = pygame.mixer.music.get_volume()


        vol -= 0.1


        pygame.mixer.music.set_volume(
            max(vol,0)
        )


        print(
            "Volume:",
            round(vol,1)
        )





    # EXIT

    elif cmd == "7":


        pygame.mixer.music.stop()


        pygame.quit()


        break