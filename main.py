import pygame
import time
from random import randint

pygame.init()

# Couleurs
BACK = (200, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 51)
YELLOW = (255, 255, 0)
DARK_BLUE = (0, 0, 100)
BLUE = (80, 80, 255)
LIGHT_GREEN = (200, 255, 200)
LIGHT_RED = (250, 128, 114)

# Fenêtre
mw = pygame.display.set_mode((500, 500))
pygame.display.set_caption("Jeu de rapidité")
clock = pygame.time.Clock()


class Area():
    def __init__(self, x=0, y=0, width=10, height=10, color=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.fill_color = color

    def color(self, new_color):
        self.fill_color = new_color

    def fill(self):
        pygame.draw.rect(mw, self.fill_color, self.rect)

    def outline(self, frame_color, thickness):
        pygame.draw.rect(mw, frame_color, self.rect, thickness)

    def collidepoint(self, x, y):
        return self.rect.collidepoint(x, y)


class Label(Area):
    def set_text(self, text, fsize=12, text_color=(0, 0, 0)):
        self.image = pygame.font.SysFont('verdana', fsize).render(text, True, text_color)

    def draw(self, shift_x=0, shift_y=0):
        # On ne remplit le rectangle que si la couleur n'est pas celle du fond
        # pour éviter des blocs moches autour du texte
        self.fill()
        mw.blit(self.image, (self.rect.x + shift_x, self.rect.y + shift_y))


# Initialisation du jeu
cards = []
num_cards = 4
x_pos = 70
for i in range(num_cards):
    new_card = Label(x_pos, 170, 70, 100, YELLOW)
    cards.append(new_card)
    x_pos += 100

# Textes statiques
time_text = Label(20, 20, 50, 50, BACK)
time_text.set_text('Time:', 40, DARK_BLUE)

score_text = Label(300, 20, 50, 50, BACK)
score_text.set_text('Count:', 40, DARK_BLUE)

# Variables de contrôle
start_time = time.time()
wait = 0
points = 0
click_target = randint(1, num_cards)
game_over = False

while not game_over:
    # 1. EFFACER L'ÉCRAN
    mw.fill(BACK)

    # 2. GESTION DU TEMPS ET DES CARTES
    if wait == 0:
        wait = 20
        click_target = randint(1, num_cards)
        for i in range(num_cards):
            cards[i].color(YELLOW)
    else:
        wait -= 1

    # 3. ÉVÉNEMENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mx, my = event.pos
            for i in range(num_cards):
                if cards[i].collidepoint(mx, my):
                    if i + 1 == click_target:
                        cards[i].color(GREEN)
                        points += 1
                    else:
                        cards[i].color(RED)
                        points -= 1

    # 4. DESSIN DES ÉLÉMENTS
    time_text.draw()
    score_text.draw()

    # Affichage du chrono dynamique
    current_duration = int(time.time() - start_time)
    timer_val = Label(150, 20, 50, 40, BACK)
    timer_val.set_text(str(current_duration), 40, DARK_BLUE)
    timer_val.draw()

    # Affichage du score dynamique
    score_val = Label(430, 20, 50, 40, BACK)
    score_val.set_text(str(points), 40, DARK_BLUE)
    score_val.draw()

    # Dessin des cartes
    for i in range(num_cards):
        cards[i].outline(BLUE, 5)
        if (i + 1) == click_target:
            cards[i].set_text('CLICK', 20)
            cards[i].draw(5, 35)
        else:
            cards[i].fill()

    # 5. CONDITIONS DE VICTOIRE / DÉFAITE
    if current_duration >= 11:
        mw.fill(LIGHT_RED)
        msg = Label(100, 200, 300, 100, LIGHT_RED)
        msg.set_text("Time's up!!!", 60, DARK_BLUE)
        msg.draw()
        game_over = True

    if points >= 5:
        mw.fill(LIGHT_GREEN)
        msg = Label(130, 150, 300, 100, LIGHT_GREEN)
        msg.set_text("You won!!!", 60, DARK_BLUE)
        msg.draw()

        res = Label(50, 250, 400, 100, LIGHT_GREEN)
        res.set_text(f"Time: {current_duration} sec", 40, DARK_BLUE)
        res.draw()
        game_over = True

    pygame.display.update()
    clock.tick(40)

# Petite pause avant de fermer
time.sleep(2)
pygame.quit()