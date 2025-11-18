import pygame
from pygame.locals import *
from sys import exit
from random import randint

pygame.init()

# Configurações básicas
largura = 640
altura = 480
x = largura // 2
y = altura // 2
velocidade = 5
relogio = pygame.time.Clock()

# Posição inicial do item
x_item = randint(40, 600)
y_item = randint(50, 430)

# Sistema de pontos
pontos = 0
fonte = pygame.font.SysFont(None, 36)

# Janela
janela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Jogo 🎮")

# ======== PERSONAGEM ========
imagem = pygame.image.load('imagem/foto.png').convert_alpha()
imagem = pygame.transform.smoothscale(imagem, (150, 150))  # Melhor qualidade
largura_img, altura_img = imagem.get_size()

# ======== ITEM - BEBIDA ========
item = pygame.image.load('imagem/bebida.png').convert_alpha()
item = pygame.transform.smoothscale(item, (200, 113))  # Mantém a proporção real
largura_item, altura_item = item.get_size()

# Loop principal
while True:
    relogio.tick(60)
    janela.fill((255, 255, 255))  # Fundo branco

    # Texto de pontuação
    mensagem = f'Pontos: {pontos}'
    texto = fonte.render(mensagem, True, (0, 0, 0))
    janela.blit(texto, (10, 10))

    # Eventos
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()

    # Movimento do personagem
    teclas = pygame.key.get_pressed()
    if teclas[K_a] or teclas[K_LEFT]:
        x -= velocidade
    if teclas[K_d] or teclas[K_RIGHT]:
        x += velocidade
    if teclas[K_w] or teclas[K_UP]:
        y -= velocidade
    if teclas[K_s] or teclas[K_DOWN]:
        y += velocidade

    # Limites da tela
    if x < 0: x = 0
    if y < 0: y = 0
    if x + largura_img > largura: x = largura - largura_img
    if y + altura_img > altura: y = altura - altura_img

    # Retângulos para colisão
    retangulo_imagem = pygame.Rect(x, y, largura_img, altura_img)
    retangulo_item = pygame.Rect(x_item, y_item, largura_item, altura_item)

    # Colisão entre personagem e item
    if retangulo_imagem.colliderect(retangulo_item):
        x_item = randint(40, 600)
        y_item = randint(50, 430)
        pontos += 1

    # Desenhar item (bebida)
    janela.blit(item, (x_item, y_item))

    # Desenhar personagem
    janela.blit(imagem, (x, y))

    pygame.display.update()
