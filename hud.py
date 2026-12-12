import pygame


class HUD:

    def __init__(self):

        self.fonte = pygame.font.SysFont(
            "Arial",
            20
        )

        self.titulo = pygame.font.SysFont(
            "Arial",
            24,
            bold=True
        )

        self.fonte_pequena = pygame.font.SysFont(
            "Arial",
            16
        )

        self.BRANCO = (255, 255, 255)
        self.PRETO = (0, 0, 0)
        self.CINZA = (40, 40, 40)
        self.AZUL = (80, 170, 255)
        self.VERDE = (0, 220, 0)
        self.AMARELO = (255, 255, 0)



    # ======================================================
    # DESENHAR HUD
    # ======================================================

    def desenhar(
        self,
        tela,
        jogadores,
        alien,
        pedidos,  # aceita um pedido ou uma lista de pedidos
        tempo,
        cozinhas
    ):
        """jogadores e cozinhas são listas paralelas (um prato por jogador)."""

        # ==================================================
        # PAINEL SUPERIOR
        # ==================================================

        pygame.draw.rect(
            tela,
            self.CINZA,
            (0, 0, 800, 90)
        )


        # ==================================================
        # VIDAS E PONTOS (uma linha por jogador)
        # ==================================================

        for i, jogador in enumerate(jogadores):

            linha = self.fonte.render(
                f"{jogador.nome}: ❤️ {jogador.vidas}  ⭐ {jogador.pontos}",
                True,
                self.BRANCO
            )

            tela.blit(
                linha,
                (15, 15 + i * 35)
            )


        # ==================================================
        # TEMPO
        # ==================================================

        txt_tempo = self.fonte.render(
            f"⏱ Tempo: {int(tempo)}",
            True,
            self.BRANCO
        )

        tela.blit(
            txt_tempo,
            (260, 10)
        )


        # ==================================================
        # CLIENTE
        # ==================================================

        if alien:

            cliente = self.fonte.render(
                f"👽 Cliente: {alien.nome}",
                True,
                self.VERDE
            )

            tela.blit(
                cliente,
                (260, 40)
            )


        # ==================================================
        # PEDIDOS (SUPORTA MÚLTIPLOS PEDIDOS)
        # ==================================================

        pygame.draw.rect(
            tela,
            (60, 60, 60),
            (450, 10, 335, 75)
        )

        lista_pedidos = pedidos if isinstance(pedidos, list) else [pedidos]

        y_pos = 15

        for i, p in enumerate(lista_pedidos):

            if hasattr(p, "prato_atual") and p.prato_atual:

                nome_prato = p.prato_atual["nome"]
                ingredientes_str = ", ".join(p.prato_atual["ingredientes"])

                texto_pedido = self.fonte.render(
                    f"P{i+1}: {nome_prato} ({ingredientes_str})",
                    True,
                    self.AMARELO if i == 0 else self.BRANCO
                )

                tela.blit(
                    texto_pedido,
                    (455, y_pos)
                )

                y_pos += 30


        # ==================================================
        # PRATO DE CADA JOGADOR
        # ==================================================

        if len(jogadores) == 1:
            posicoes = [(520, 270)]
        else:
            posicoes = [(520, 130), (660, 130)]

        for jogador, cozinha, (x, largura) in zip(jogadores, cozinhas, posicoes):

            self._desenhar_prato(
                tela,
                x,
                largura,
                jogador.nome,
                cozinha.mostrar_prato()
            )


    # ======================================================
    # PAINEL DO PRATO
    # ======================================================

    def _desenhar_prato(self, tela, x, largura, nome, ingredientes):

        pygame.draw.rect(
            tela,
            (25, 25, 25),
            (x, 410, largura, 80)
        )

        titulo = self.fonte_pequena.render(
            f"{nome}:",
            True,
            self.AZUL
        )

        tela.blit(titulo, (x + 8, 414))

        if len(ingredientes) == 0:

            linhas = ["(vazio)"]

        else:

            # quebra a lista de ingredientes em linhas que cabem no painel
            linhas = []
            atual = ""

            for ing in ingredientes:

                tentativa = ing if atual == "" else atual + ", " + ing

                if self.fonte_pequena.size(tentativa)[0] <= largura - 16:
                    atual = tentativa
                else:
                    linhas.append(atual)
                    atual = ing

            linhas.append(atual)

        for n, linha in enumerate(linhas[:3]):

            texto = self.fonte_pequena.render(
                linha,
                True,
                self.BRANCO
            )

            tela.blit(texto, (x + 8, 436 + n * 17))
