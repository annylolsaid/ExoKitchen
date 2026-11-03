import math
import os

import pygame
import sys

from personagens import Hoshigo, Carlo
from mapa import Mapa
from inimigos import AlienCalmo
from pedidos import Pedido
from cozinha import Cozinha
from hud import HUD



def iniciar_jogo():

    # ==========================================
    # INICIALIZAÇÃO
    # ==========================================

    pygame.init()


    LARGURA = 800
    ALTURA = 500


    TELA = pygame.display.set_mode(
        (LARGURA, ALTURA)
    )

    pygame.display.set_caption(
        "Exo Kitchen"
    )


    clock = pygame.time.Clock()

    FPS = 60



    # ==========================================
    # OBJETOS
    # ==========================================

    mapa = Mapa()


    # Co-op: Hoshigo (WASD + E/F) e Carlo (setas + K/L)
    hoshigo = Hoshigo(100, 250)
    carlo = Carlo(180, 250)

    jogadores = [hoshigo, carlo]


    alien = AlienCalmo(
        "Zorblax",
        700,
        90
    )


    pedido = Pedido()

    pedido.gerar_pedido()



    # Cada jogador carrega o seu próprio prato
    cozinhas = {
        hoshigo: Cozinha(),
        carlo: Cozinha()
    }

    hud = HUD()



    tempo = 300


    fonte = pygame.font.SysFont(
        "Arial",
        20
    )


    mensagens = []



    # ==========================================
    # LOOP DO JOGO
    # ==========================================

    rodando = True


    while rodando:


        clock.tick(FPS)



        # ======================================
        # EVENTOS
        # ======================================

        # Teclas de ação pressionadas neste quadro (cada jogador tem as suas)
        pegou = set()

        entregou = set()

        for event in pygame.event.get():


            if event.type == pygame.QUIT:

                rodando = False

            if event.type == pygame.KEYDOWN:

                for jogador in jogadores:

                    if event.key == jogador.controles["pegar"]:
                        pegou.add(jogador)

                    if event.key == jogador.controles["entregar"]:
                        entregou.add(jogador)



        # ======================================
        # JOGADOR
        # ======================================

        for jogador in jogadores:

            jogador.mover()

            mapa.colisao(
                jogador
            )

            # Sprite com prato enquanto houver ingrediente no prato DESTE jogador
            jogador.com_prato = len(cozinhas[jogador].mostrar_prato()) > 0



        # ======================================
        # ALIEN
        # ======================================

        alien.atualizar()



        # ======================================
        # TEMPO
        # ======================================

        tempo -= 1 / FPS


        if tempo < 0:
            tempo = 0

        mensagens = []



        # ======================================
        # PEGAR INGREDIENTES
        # ======================================

        ingredientes = [

            ("Tomate", mapa.tomate),

            ("Queijo", mapa.queijo),

            ("Carne", mapa.carne),

            ("Pão", mapa.pao),

            ("Massa", mapa.massa)

        ]


        for jogador in jogadores:

            tecla_pegar = pygame.key.name(
                jogador.controles["pegar"]
            ).upper()

            for nome, objeto in ingredientes:

                if jogador.rect.colliderect(
                    objeto
                ):

                    mensagens.append(
                        f"{jogador.nome}: {tecla_pegar} para pegar {nome}"
                    )

                    if jogador in pegou:

                        cozinhas[jogador].adicionar_ingrediente(
                            nome
                        )



        # ======================================
        # ENTREGAR PEDIDO
        # ======================================

        for jogador in jogadores:

            if jogador.rect.colliderect(
                alien.rect
            ):

                tecla_entregar = pygame.key.name(
                    jogador.controles["entregar"]
                ).upper()

                mensagens.append(
                    f"{jogador.nome}: {tecla_entregar} para entregar"
                )

                if jogador in entregou:

                    prato = cozinhas[jogador].entregar()

                    if pedido.verificar(
                        prato
                    ):

                        jogador.adicionar_pontos(
                            20
                        )

                        alien.reagir()

                        print(
                            f"Pedido correto! ({jogador.nome})"
                        )

                    else:

                        jogador.perder_vida()

                        print(
                            f"Pedido errado! ({jogador.nome})"
                        )

                    pedido.novo_pedido()



        # ======================================
        # DESENHO
        # ======================================

        mapa.desenhar(
            TELA
        )


        alien.desenhar(
            TELA
        )


        # Quem está mais abaixo na tela é desenhado por cima
        for jogador in sorted(
            jogadores,
            key=lambda j: j.rect.bottom
        ):

            jogador.desenhar(
                TELA,
                fonte
            )


        hud.desenhar(
            TELA,
            jogadores,
            alien,
            pedido,
            tempo,
            [cozinhas[j] for j in jogadores]
        )


        # ======================================
        # MENSAGENS (uma caixa por mensagem)
        # ======================================

        for i, mensagem in enumerate(mensagens[:2]):

            y_caixa = 455 - i * 34

            pygame.draw.rect(
                TELA,
                (0,0,0),
                (200,y_caixa,310,30)
            )

            texto = fonte.render(
                mensagem,
                True,
                (255,255,255)
            )

            TELA.blit(
                texto,
                (215,y_caixa + 5)
            )


        pygame.display.flip()

    pygame.quit()







if __name__ == "__main__":

    iniciar_jogo()