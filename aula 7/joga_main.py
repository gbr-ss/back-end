import pygame
import random
import sys

pygame.init()
pygame.display.set_caption("Jogo da cobrinha")
LARGURA, ALTURA = 1200, 800
TELA = pygame.display.set_mode((LARGURA, ALTURA))
relogio = pygame.time.Clock()

# Cores
ROXO = (120, 0, 190)
BRANCO = (255, 255, 255)
VERMELHO = (255, 0, 0)
VERDE = (0, 255, 0)
CINZA_ESCURO = (50, 50, 50)

tamanho_quadrado = 20
velocidade_jogo = 20

def gerar_comida():
    x = random.randrange(0, LARGURA - tamanho_quadrado, tamanho_quadrado)
    y = random.randrange(0, ALTURA - tamanho_quadrado, tamanho_quadrado)
    return x, y

def desenhar_comida(x, y):
    pygame.draw.rect(TELA, VERMELHO, (x, y, tamanho_quadrado, tamanho_quadrado))

def desenhar_cobra(corpo):
    for parte in corpo:
        pygame.draw.rect(TELA, BRANCO, (parte[0], parte[1], tamanho_quadrado, tamanho_quadrado))

def mostrar_pontos(pontos):
    fonte = pygame.font.SysFont("Arial", 30)
    texto = fonte.render(f"Ponto: {pontos}", True, VERDE)
    TELA.blit(texto, (10, 10))

def mostrar_game_over():
    # Mostrar texto "SE F*DEU" por 2 segundos
    fonte_texto = pygame.font.SysFont("Arial", 60, bold=True)
    texto = fonte_texto.render("SE F*DEU", True, BRANCO)
    texto_rect = texto.get_rect(center=(LARGURA // 2, ALTURA // 2))

    TELA.fill(ROXO)
    TELA.blit(texto, texto_rect)
    pygame.display.update()
    pygame.time.delay(2000)  # Espera 2 segundos

    # Mostrar imagem, texto "VENHA SOFRER DE NOVO" e botão RETRY
    try:
        imagem = pygame.image.load("gameover.jpg")
        imagem = pygame.transform.scale(imagem, (LARGURA, ALTURA))
    except Exception as e:
        print("Erro ao carregar imagem:", e)
        return

    fonte_venha = pygame.font.SysFont("Arial", 50, bold=True)
    texto_venha = fonte_venha.render("VENHA SOFRER DE NOVO", True, BRANCO)
    texto_venha_rect = texto_venha.get_rect(center=(LARGURA // 2, ALTURA // 2 + 40))

    fonte_botao = pygame.font.SysFont("Arial", 40, bold=True)
    botao_texto = fonte_botao.render("RETRY", True, BRANCO)
    botao_rect = botao_texto.get_rect(center=(LARGURA // 2, ALTURA // 2 + 120))
    botao_area = pygame.Rect(botao_rect.left - 20, botao_rect.top - 10, botao_rect.width + 40, botao_rect.height + 20)

    rodando_game_over = True
    while rodando_game_over:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                if botao_area.collidepoint(evento.pos):
                    rodando_game_over = False  # Sai do game over para reiniciar o jogo

        TELA.blit(imagem, (0, 0))
        TELA.blit(texto_venha, texto_venha_rect)

        pygame.draw.rect(TELA, CINZA_ESCURO, botao_area)  # retângulo cinza escuro
        pygame.draw.rect(TELA, BRANCO, botao_area, 3)     # borda branca
        TELA.blit(botao_texto, botao_rect)

        pygame.display.update()
        relogio.tick(30)

def jogar():
    x = LARGURA // 2
    y = ALTURA // 2
    velocidade_x = 0
    velocidade_y = 0
    corpo_cobra = []
    tamanho_cobra = 1
    comida_x, comida_y = gerar_comida()

    while True:
        TELA.fill(ROXO)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_w and velocidade_y == 0:
                    velocidade_x, velocidade_y = 0, -tamanho_quadrado
                elif evento.key == pygame.K_s and velocidade_y == 0:
                    velocidade_x, velocidade_y = 0, tamanho_quadrado
                elif evento.key == pygame.K_d and velocidade_x == 0:
                    velocidade_x, velocidade_y = tamanho_quadrado, 0
                elif evento.key == pygame.K_a and velocidade_x == 0:
                    velocidade_x, velocidade_y = -tamanho_quadrado, 0

        x += velocidade_x
        y += velocidade_y

        corpo_cobra.append([x, y])
        if len(corpo_cobra) > tamanho_cobra:
            del corpo_cobra[0]

        if x < 0 or x >= LARGURA or y < 0 or y >= ALTURA or [x, y] in corpo_cobra[:-1]:
            mostrar_game_over()
            return jogar()

        if x == comida_x and y == comida_y:
            tamanho_cobra += 1
            comida_x, comida_y = gerar_comida()

        desenhar_comida(comida_x, comida_y)
        desenhar_cobra(corpo_cobra)
        mostrar_pontos(tamanho_cobra - 1)

        pygame.display.update()
        relogio.tick(velocidade_jogo)

jogar()
