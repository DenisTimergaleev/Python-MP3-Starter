from PIL import Image
import tkinter as Tk
import pygame


im = Image.open("images (1).jpg")
im.show()

def music_player():
    pygame.init()
    pygame.mixer.music.load("loud annoying sound.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(100000000000000000000000000000000000000000)
music_player()

