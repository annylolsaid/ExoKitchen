import pygame


class EasterEggAlface:
    """
    Easter egg: se os jogadores entregarem 3 pedidos corretos em menos
    de 30 segundos, TODOS os ingredientes viram alface.

    Os tempos são medidos em segundos de jogo (não em tempo real),
    então o relógio do jogo é quem manda.
    """

    PEDIDOS_NECESSARIOS = 3
    JANELA_SEGUNDOS = 30
    DURACAO_AVISO = 4  # segundos que o aviso fica na tela

    def __init__(self):

        self.ativo = False

        # Instantes (em segundos de jogo) das últimas entregas corretas
        self.entregas = []

        self.tempo_aviso = 0


    def registrar_entrega(self, agora):
        """Chame a cada pedido CORRETO. Retorna True quando o easter egg dispara."""

        if self.ativo:
            return False

        self.entregas.append(agora)

        # só interessam as últimas N entregas
        self.entregas = self.entregas[-self.PEDIDOS_NECESSARIOS:]

        if (
            len(self.entregas) == self.PEDIDOS_NECESSARIOS
            and agora - self.entregas[0] < self.JANELA_SEGUNDOS
        ):

            self.ativo = True
            self.tempo_aviso = self.DURACAO_AVISO

            print("EASTER EGG: modo alface ativado!")

            return True

        return False


    def atualizar(self, dt):

        if self.tempo_aviso > 0:
            self.tempo_aviso = max(0, self.tempo_aviso - dt)


    def desenhar_aviso(self, tela, fonte):

        if self.tempo_aviso <= 0:
            return

        texto = fonte.render(
            "MODO ALFACE ATIVADO!",
            True,
            (255, 255, 255)
        )

        rect = texto.get_rect(center=(400, 120))

        fundo = rect.inflate(30, 16)

        pygame.draw.rect(tela, (30, 140, 40), fundo, border_radius=8)
        pygame.draw.rect(tela, (150, 255, 120), fundo, 3, border_radius=8)

        tela.blit(texto, rect)
