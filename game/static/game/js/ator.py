import pygame
from .imagens import imagemAviao, imagemBarco1


barco_width, barco_height = imagemBarco1.get_size()
aviao_width = barco_width / 2
aviao_height = barco_height / 2
imagemAviao = pygame.transform.scale(imagemAviao, (aviao_width, aviao_height))

def mostraAtor(screen, player_x, player_y):
    """
    Desenha o avião (ator) na tela.
    :param screen: superfície pygame onde será desenhado
    :param player_x: posição X do avião
    :param player_y: posição Y do avião
    """
   
    screen.blit(imagemAviao, (player_x, player_y))
