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
from tela_final import tela_game_over

# ==========================================
# CONFIGURAÇÕES GERAIS
# ==========================================

LARGURA = 800
ALTURA = 500

FPS = 60

BASE_PATH = os.path.dirname(
    os.path.abspath(__file__)
)

# Imagens da tela inicial
PASTA_MENU = os.path.join(
    BASE_PATH,
    "Tela_Inicial"
)


# ==========================================
# CONFIGURAÇÕES GERAIS
# ==========================================

<<<<<<< HEAD
# ==========================================
# TELA INICIAL
# ==========================================

class Fundo:


=======
LARGURA = 800
ALTURA = 500

FPS = 60

BASE_PATH = os.path.dirname(
    os.path.abspath(__file__)
)

# Imagens da tela inicial
PASTA_MENU = os.path.join(
    BASE_PATH,
    "Tela_Inicial"
)



# ==========================================
# TELA INICIAL
# ==========================================

class Fundo:
    """Fundo da tela inicial, rolando para a esquerda em loop."""

>>>>>>> 9529cba8660a3f4472ab0a94922aaa12ad127b55
    def __init__(self, bg_path):

        self.bg = pygame.image.load(
            bg_path
        ).convert_alpha()

        self.img_x = self.bg.get_width()

        self.tiles = math.ceil(
            LARGURA / self.img_x
        ) + 1

        self.scroll = 0


    def atualizar(self):

        self.scroll -= 0.5

        if self.scroll <= -self.img_x:

            self.scroll = 0


    def desenhar(self, superficie):

        for i in range(self.tiles):

            superficie.blit(
                self.bg,
                (
                    i * self.img_x + self.scroll,
                    0
                )
            )



class Botao:
<<<<<<< HEAD
=======
    """Botão da tela inicial feito a partir de um sprite."""
>>>>>>> 9529cba8660a3f4472ab0a94922aaa12ad127b55

    def __init__(self, x, y, largura, altura, sprite_path):

        self.rect = pygame.Rect(
            x,
            y,
            largura,
            altura
        )

        self.sprite = pygame.image.load(
            sprite_path
        ).convert_alpha()

        self.sprite = pygame.transform.scale(
            self.sprite,
            (largura, altura)
        )


    def desenhar(self, superficie):

        superficie.blit(
            self.sprite,
            self.rect
        )


    def clicado(self, pos):

        return self.rect.collidepoint(
            pos
        )



def tela_inicial(TELA, clock):
<<<<<<< HEAD
=======
    """
    Mostra o menu inicial.

    Retorna True se o jogador clicou em "Jogar"
    e False se clicou em "Sair" ou fechou a janela.
    """
>>>>>>> 9529cba8660a3f4472ab0a94922aaa12ad127b55

    titulo_img = pygame.image.load(
        os.path.join(PASTA_MENU, "titulo.png")
    ).convert_alpha()

    titulo_img = pygame.transform.scale(
        titulo_img,
        (540, 455)
    )

    titulo_rect = titulo_img.get_rect(
        center=(LARGURA // 2, 180)
    )


    fundo = Fundo(
        os.path.join(PASTA_MENU, "background.png")
    )

    botao_jogar = Botao(
        300, 250, 200, 75,
        os.path.join(PASTA_MENU, "botão_jogar.png")
    )

    botao_creditos = Botao(
        300, 335, 200, 75,
        os.path.join(PASTA_MENU, "botão_créditos.png")
    )

    botao_sair = Botao(
        300, 420, 200, 75,
        os.path.join(PASTA_MENU, "botão_sair.png")
    )


    while True:

        clock.tick(FPS)


        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                return False

            if event.type == pygame.MOUSEBUTTONDOWN:

                if botao_jogar.clicado(event.pos):

                    return True

                elif botao_creditos.clicado(event.pos):

                    print("Desenvolvido pela ExoTeam")

                elif botao_sair.clicado(event.pos):

                    return False


        fundo.atualizar()

        fundo.desenhar(TELA)

        TELA.blit(
            titulo_img,
            titulo_rect
        )

        botao_jogar.desenhar(TELA)

        botao_creditos.desenhar(TELA)

        botao_sair.desenhar(TELA)

        pygame.display.update()



# ==========================================
# JOGO
# ==========================================

def iniciar_jogo(TELA, clock):

    # ==========================================
    # OBJETOS
    # ==========================================

    mapa = Mapa()

    hoshigo = Hoshigo(100, 250)
    carlo = Carlo(180, 250)

<<<<<<< HEAD
=======
    # Co-op: Hoshigo (WASD + E/F) e Carlo (setas + K/L)
    hoshigo = Hoshigo(100, 250)
    carlo = Carlo(180, 250)

>>>>>>> 9529cba8660a3f4472ab0a94922aaa12ad127b55
    jogadores = [hoshigo, carlo]


    alien = AlienCalmo(
        "Zorblax",
        700,
        90
    )


    pedido = Pedido()

    pedido.gerar_pedido()

    cozinhas = {
        hoshigo: Cozinha(),
        carlo: Cozinha()
    }

<<<<<<< HEAD
=======

    # Cada jogador carrega o seu próprio prato
    cozinhas = {
        hoshigo: Cozinha(),
        carlo: Cozinha()
    }

>>>>>>> 9529cba8660a3f4472ab0a94922aaa12ad127b55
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

<<<<<<< HEAD
=======
        # Teclas de ação pressionadas neste quadro (cada jogador tem as suas)
>>>>>>> 9529cba8660a3f4472ab0a94922aaa12ad127b55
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

<<<<<<< HEAD
=======
            # Sprite com prato enquanto houver ingrediente no prato DESTE jogador
>>>>>>> 9529cba8660a3f4472ab0a94922aaa12ad127b55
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


<<<<<<< HEAD
=======
        # Quem está mais abaixo na tela é desenhado por cima
>>>>>>> 9529cba8660a3f4472ab0a94922aaa12ad127b55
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


<<<<<<< HEAD
        # ======================================
        # FIM DE JOGO (tempo esgotado)
        # ======================================

        if tempo <= 0:

            return jogadores, TELA.copy()

    return None


=======
>>>>>>> 9529cba8660a3f4472ab0a94922aaa12ad127b55





# ==========================================
# PROGRAMA PRINCIPAL
# ==========================================

def main():

    pygame.init()

    TELA = pygame.display.set_mode(
        (LARGURA, ALTURA)
    )

    pygame.display.set_caption(
        "Exo Kitchen"
    )

    clock = pygame.time.Clock()

<<<<<<< HEAD
    if tela_inicial(TELA, clock):

        while True:

            resultado = iniciar_jogo(TELA, clock)

            # None = fechou a janela durante a partida
            if resultado is None:
                break

            jogadores, ultima_cena = resultado

            acao = tela_game_over(TELA, clock, jogadores, ultima_cena)

            if acao != "jogar":
                break
=======

    # Menu primeiro; o jogo só começa se clicar em "Jogar"
    if tela_inicial(TELA, clock):

        iniciar_jogo(TELA, clock)
>>>>>>> 9529cba8660a3f4472ab0a94922aaa12ad127b55


    pygame.quit()

    sys.exit()



if __name__ == "__main__":

    main()