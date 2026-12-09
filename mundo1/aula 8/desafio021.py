# Faça um programa em python que abra e reproduza o áudio de um arquivo MP3.

from pygame import mixer
mixer.init() # inicializa o mixer
mixer.music.load('/home/gab/Músicas/Lonely.mp3') # Caminho do arquivo de áudio
mixer.music.play() # reproduz o áudio

import time
time.sleep(255) # tempo de duração da música em segundos

# Ao realizar o programa, tive que instalar a biblioteca pygame num ambiente virtual (.venv), depois selecionei o interpretador do ambiente virtual no VS Code, e então executei o programa. A música foi reproduzida com sucesso.