# Correção do desafio 21: Faça um programa em Python que abra e reproduza o áudio de um arquivo MP3.

import pygame
pygame.init()
pygame.mixer.music.load("/home/gab/Músicas/Beautiful.mp3")
pygame.mixer.music.play()

import time
time.sleep(10)  # Aguarda 10 segundos para o áudio tocar antes de encerrar o programa
