import sys
import pygame
from settings import Settings
from ship import Ship


class AlienIvasion:
    """Classe geral para gerenciar ativos e comportamentos do jogo"""

    def __init__(self):
        """Inicializa o jogo e crie recursos do jogo"""
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien Invasion")
        self.ship = Ship(self)

        # Define a cor do background
        self.bg_collor = (230, 230, 230)

    def run_game(self):
        """Inicia o loop principal do jogo"""
        while True:
            # Observa eventos do mouse e teclado
            self._check_events()

            # Redesenha a tela durante cada passagem pelo loop
            self.screen.fill(self.settings.bg_collor)
            self.ship.blitme()

            # Deixa a tela desenhada mais recente possível
            pygame.display.flip()
            self.clock.tick(60)

    def _check_events(self):
        """Responde as teclas pressionadas e a eventos de mouse"""
        for event in pygame.event.get():
            print(event)
            if event.type == pygame.QUIT:
                sys.exit()


if __name__ == '__main__':
    # Cria uma instância do jogo e execute o jogo
    ai = AlienIvasion()
    print(ai.screen)
    ai.run_game()
