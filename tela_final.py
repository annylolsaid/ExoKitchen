import os

import pygame


LARGURA = 800
ALTURA = 500
FPS = 60

BASE_PATH = os.path.dirname(os.path.abspath(__file__))
PASTA_MENU = os.path.join(BASE_PATH, "Tela_Inicial")

# Pontuação (soma dos dois jogadores) necessária para vencer
PONTOS_VITORIA = 50


def venceu(jogadores):
    """Vitória se o time (soma dos pontos dos jogadores) atingir a meta."""

    return sum(j.pontos for j in jogadores) >= PONTOS_VITORIA


def _carregar_botao(nome_arquivo, x, y, largura, altura):

    imagem = pygame.image.load(
        os.path.join(PASTA_MENU, nome_arquivo)
    ).convert_alpha()

    imagem = pygame.transform.scale(imagem, (largura, altura))

    return imagem, pygame.Rect(x, y, largura, altura)


def tela_game_over(TELA, clock, jogadores, fundo=None):
    """
    Mostra a tela de fim de jogo (vitória ou derrota).

    `fundo` é um print da última cena do jogo, que fica escurecido atrás
    do painel. Retorna:
        "jogar"  -> jogar novamente
        "sair"   -> sair do jogo (botão Sair, ESC ou fechar a janela)
    """

    pontos_total = sum(j.pontos for j in jogadores)

    ganhou = venceu(jogadores)

    if ganhou:
        titulo = "VITÓRIA!"
        subtitulo = "A humanidade está salva! Kaublorg aprovou a comida."
        cor_titulo = (90, 230, 110)
        cor_tom = (0, 70, 20, 170)
    else:
        titulo = "DERROTA"
        subtitulo = "Os alienígenas ficaram insatisfeitos com a comida."
        cor_titulo = (240, 80, 80)
        cor_tom = (90, 0, 0, 170)

    # ----- Fundo: última cena do jogo escurecida e com um tom de cor -----
    if fundo is None:
        fundo = pygame.Surface((LARGURA, ALTURA))
        fundo.fill((20, 20, 30))

    camada = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
    camada.fill(cor_tom)

    # ----- Fontes -----
    fonte_titulo = pygame.font.SysFont("Arial", 64, bold=True)
    fonte_sub = pygame.font.SysFont("Arial", 20)
    fonte_pontos = pygame.font.SysFont("Arial", 32, bold=True)
    fonte_normal = pygame.font.SysFont("Arial", 20)
    fonte_dica = pygame.font.SysFont("Arial", 16)

    # ----- Painel central -----
    painel = pygame.Rect(0, 0, 560, 400)
    painel.center = (LARGURA // 2, ALTURA // 2)

    # ----- Botões (reaproveitam os sprites do menu inicial) -----
    img_jogar, rect_jogar = _carregar_botao(
        "botão_jogar.png", painel.centerx - 215, painel.bottom - 115, 200, 75
    )

    img_sair, rect_sair = _carregar_botao(
        "botão_sair.png", painel.centerx + 15, painel.bottom - 115, 200, 75
    )

    def centralizado(texto, fonte, cor, y):

        render = fonte.render(texto, True, cor)

        TELA.blit(render, render.get_rect(midtop=(LARGURA // 2, y)))

    while True:

        clock.tick(FPS)

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                return "sair"

            if event.type == pygame.KEYDOWN:

                if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_r):

                    return "jogar"

                if event.key == pygame.K_ESCAPE:

                    return "sair"

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

                if rect_jogar.collidepoint(event.pos):

                    return "jogar"

                if rect_sair.collidepoint(event.pos):

                    return "sair"

        # ----- Desenho -----
        TELA.blit(fundo, (0, 0))
        TELA.blit(camada, (0, 0))

        pygame.draw.rect(TELA, (30, 30, 40), painel, border_radius=16)
        pygame.draw.rect(TELA, cor_titulo, painel, width=4, border_radius=16)

        centralizado(titulo, fonte_titulo, cor_titulo, painel.top + 20)

        centralizado(subtitulo, fonte_sub, (230, 230, 230), painel.top + 100)

        centralizado(
            f"Pontos: {pontos_total}  (meta: {PONTOS_VITORIA})",
            fonte_pontos,
            (255, 255, 255),
            painel.top + 145
        )

        for i, jogador in enumerate(jogadores):

            centralizado(
                f"{jogador.nome}: {jogador.pontos} pontos",
                fonte_normal,
                (200, 200, 200),
                painel.top + 195 + i * 28
            )

        TELA.blit(img_jogar, rect_jogar)
        TELA.blit(img_sair, rect_sair)

        centralizado(
            "ENTER: jogar novamente   |   ESC: sair",
            fonte_dica,
            (170, 170, 170),
            painel.bottom - 30
        )

        pygame.display.flip()