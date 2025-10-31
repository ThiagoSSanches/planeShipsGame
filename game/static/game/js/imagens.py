import pygame

# Inicializa mixer de áudio
pygame.mixer.init()

# Carregar imagens
imagemDoLocal = pygame.image.load("game/static/game/imagens/marvertical.jpg")
imagemAviao   = pygame.image.load("game/static/game/imagens/fighterjet.png")
imagemBarco1  = pygame.image.load("game/static/game/imagens/barco1-1.png")

# Carregar sons
#somDaTrilha  = "game/static/game/sons/musicafundo.mp4"
#somDaColisao = pygame.mixer.Sound("game/static/game/sons/collision.mp4")
#somDaBala    = pygame.mixer.Sound("game/static/game/sons/bullets.mp4")
#somGameOver  = pygame.mixer.Sound("game/static/game/sons/gameover1.mp3")

# Inicia música de fundo em loop
#pygame.mixer.music.load(somDaTrilha)
#pygame.mixer.music.play(-1)
