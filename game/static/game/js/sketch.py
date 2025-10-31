import pygame, random, sys
from .imagens import imagemDoLocal, imagemBarco1, imagemAviao 
from .ator import mostraAtor

# Inicialização do pygame
pygame.init()

# Configurações da tela
WIDTH, HEIGHT = 1920, 1080
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Caça Barcos")

# Variáveis do jogo
aviao_width, aviao_height = imagemAviao.get_size()
enemy_w, enemy_h = imagemBarco1.get_size()
enemy_width = imagemBarco1.get_width()
enemy_height = imagemBarco1.get_height()

player_x, player_y = WIDTH // 2, HEIGHT - 300
bullets = []
enemies = []
score = 0
imagem_fundo = pygame.transform.scale(imagemDoLocal, (WIDTH, HEIGHT))
# Cria inimigos iniciais
for i in range(10):
    x = random.randint(0, WIDTH - enemy_width)
    y = 0
    enemies.append([x, y])

# Controle de FPS
clock = pygame.time.Clock()
running = True

# Loop principal do jogo
while running:
    # Fundo
    screen.blit(imagem_fundo, (0, 0))
    

    # Eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            bullet_x = player_x + aviao_width // 2 - 500
            bullet_y = player_y
            bullets.append([bullet_x, bullet_y])
            #somDaBala.play()

    # Atualiza posição do jogador (segue o mouse)
    mouse_x, _ = pygame.mouse.get_pos()
    player_x = mouse_x
    mostraAtor(screen, player_x, player_y)

    # Balas
    for bala in bullets[:]:
        bala[1] -= 10
        pygame.draw.circle(screen, (255, 0, 0), (bala[0], bala[1]), 5)
        if bala[1] < 0:
            bullets.remove(bala)
        for enemy in enemies[:]:
            enemy_rect = pygame.Rect(enemy[0], enemy[1], enemy_w, enemy_h)
            bullet_center = (bala[0], bala[1])
            closest_x = max(enemy_rect.left, min(bullet_center[0], enemy_rect.right))
            closest_y = max(enemy_rect.top, min(bullet_center[1], enemy_rect.bottom))
            dist_x = bullet_center[0] - closest_x
            dist_y = bullet_center[1] - closest_y

            if (dist_x**2 + dist_y**2) <= 5**2:
                enemies.remove(enemy)
                bullets.remove(bala)
                # Novo inimigo: x aleatório, y = 0 (topo)
                new_enemy_x = random.randint(0, WIDTH - enemy_w)
                enemies.append([new_enemy_x, 0])
                score += 1
                break

    # Inimigos
    for enemy in enemies[:]:
        enemy[1] += 9
        screen.blit(imagemBarco1, (enemy[0], enemy[1]))
        if enemy[1] > HEIGHT:
            font = pygame.font.Font(None, 74)
            text = font.render("GAME OVER!!!", True, (255, 255, 255))
            screen.blit(text, (WIDTH // 2 - 150, HEIGHT // 2 - 30))
            #somGameOver.play()
            pygame.display.flip()
            pygame.time.wait(3000)
            pygame.quit()
            sys.exit()

        # Colisão bala x inimigo
        #for bala in bullets[:]:
            #if abs(enemy[0] - bala[0]) < 55 and abs(enemy[1] - bala[1]) < 55:
                #enemies.remove(enemy)
                #bullets.remove(bala)
                #somDaColisao.play()
                #enemies.append([random.randint(0, 350), random.randint(-1000, 0)])
                #score += 1

    # Placar
    font = pygame.font.Font(None, 36)
    text = font.render(str(score), True, (255, 255, 255))
    screen.blit(text, (30, 25))

    # Atualiza tela
    pygame.display.flip()
    clock.tick(60)
