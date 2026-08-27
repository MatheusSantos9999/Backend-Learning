""" Plays an audio file using pygame
    Replace the path below with your own audio file before running """

import pygame

pygame.init()

pygame.mixer.init()

pygame.mixer.music.load("")

pygame.mixer.music.play()