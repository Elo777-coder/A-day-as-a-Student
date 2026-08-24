import pygame
from pygame.locals import *
import random

pygame.init()

clock = pygame.time.Clock()
fps = 60

screen_width = 1000
screen_height = 1000

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Stundentday')

tile_size = 100

bg_img = pygame.image.load('img/background2.png')
bg_img = pygame.transform.scale(bg_img, (1000, 1000))

# Sprites des objets qui tombent
object_size = 70

devoir_img = pygame.image.load('img/devoirs_transparent.png')
devoir_img = pygame.transform.smoothscale(devoir_img, (object_size, object_size))

manette_img = pygame.image.load('img/manette_transparent.png')
manette_img = pygame.transform.smoothscale(manette_img, (object_size, object_size))


class Player():
    def __init__(self, x, y):
        img = pygame.image.load('img/anime_player_bis-remove-bg-io.png')
        self.image = pygame.transform.scale(img, (100, 100))
        self.rect = self.image.get_rect()
        self.width = self.image.get_width()
        self.height = self.image.get_height()
        self.rect.x = x
        self.rect.y = y

    def update(self):
        dx = 0
        dy = 0

        key = pygame.key.get_pressed()

        if key[pygame.K_UP]:
            dy -= 15
        if key[pygame.K_DOWN]:
            dy += 15
        if key[pygame.K_LEFT]:
            dx -= 15
        if key[pygame.K_RIGHT]:
            dx += 15

        # Déplacement horizontal
        self.rect.x += dx

        # Collision avec les meubles à gauche et à droite
        for tile in world.tile_list:
            if self.rect.colliderect(tile[1]):

                if dx > 0:
                    self.rect.right = tile[1].left

                if dx < 0:
                    self.rect.left = tile[1].right

        # Déplacement vertical
        self.rect.y += dy

        # Collision avec les meubles en haut et en bas
        for tile in world.tile_list:
            if self.rect.colliderect(tile[1]):

                if dy > 0:
                    self.rect.bottom = tile[1].top

                if dy < 0:
                    self.rect.top = tile[1].bottom

        # Limites de la map
        if self.rect.left < 0:
            self.rect.left = 0

        if self.rect.right > screen_width:
            self.rect.right = screen_width

        if self.rect.top < 0:
            self.rect.top = 0

        if self.rect.bottom > screen_height:
            self.rect.bottom = screen_height

        # Affichage du joueur
        screen.blit(self.image, self.rect)
        pygame.draw.rect(screen, (255, 255, 255), self.rect, 2)


class World():
    def __init__(self, data):
        self.tile_list = []

        sofa1_img = pygame.image.load('img/sofa3.png')
        sofa2_img = pygame.image.load('img/sofa1.png')
        chair_img = pygame.image.load('img/cinema-chair-top-view-hi.png')

        row_count = 0

        for row in data:
            col_count = 0

            for tile in row:

                if tile == 1:
                    img = pygame.transform.scale(sofa1_img, (tile_size, tile_size))
                    img_rect = img.get_rect()
                    img_rect.x = col_count * tile_size
                    img_rect.y = row_count * tile_size
                    tile = (img, img_rect)
                    self.tile_list.append(tile)

                if tile == 2:
                    img = pygame.transform.scale(sofa2_img, (tile_size, tile_size))
                    img_rect = img.get_rect()
                    img_rect.x = col_count * tile_size
                    img_rect.y = row_count * tile_size
                    tile = (img, img_rect)
                    self.tile_list.append(tile)

                if tile == 3:
                    img = pygame.transform.scale(chair_img, (tile_size, tile_size))
                    img_rect = img.get_rect()
                    img_rect.x = col_count * tile_size
                    img_rect.y = row_count * tile_size
                    tile = (img, img_rect)
                    self.tile_list.append(tile)

                col_count += 1

            row_count += 1

    def draw(self):
        for tile in self.tile_list:
            screen.blit(tile[0], tile[1])


world_data = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, 2, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 3, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 1, 2, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
]


player = Player(500, screen_height - 600)
world = World(world_data)


def draw_grid():
    for line in range(0, 11):
        pygame.draw.line(
            screen,
            (255, 255, 255),
            (0, line * tile_size),
            (screen_width, line * tile_size)
        )

        pygame.draw.line(
            screen,
            (255, 255, 255),
            (line * tile_size, 0),
            (line * tile_size, screen_height)
        )


# Liste des objets qui tombent
falling_objects = []

# Score
score = 0

# Police du score
font = pygame.font.SysFont("Arial", 40)

# Compteur pour faire apparaître les objets
spawn_counter = 0

# État du jeu : au lancement, le jeu est en pause sur l'écran START
game_started = False

# Position de départ du joueur pour pouvoir faire REPLAY
player_start_x = 500
player_start_y = screen_height - 600

# Boutons
button_font = pygame.font.SysFont("Arial", 30, bold=True)
start_button = pygame.Rect(screen_width // 2 - 100, screen_height // 2 - 35, 200, 70)
replay_button = pygame.Rect(230, 15, 150, 50)


def reset_game():
    global score, spawn_counter, game_started

    score = 0
    spawn_counter = 0
    falling_objects.clear()

    player.rect.x = player_start_x
    player.rect.y = player_start_y

    # REPLAY renvoie à l'écran d'attente avec voile gris + bouton START
    game_started = False


def draw_button(rect, text):
    pygame.draw.rect(screen, (245, 245, 245), rect, border_radius=12)
    pygame.draw.rect(screen, (40, 40, 40), rect, 3, border_radius=12)

    text_surface = button_font.render(text, True, (30, 30, 30))
    text_rect = text_surface.get_rect(center=rect.center)
    screen.blit(text_surface, text_rect)


run = True

while run:

    clock.tick(fps)

    # --------------------------------
    # EVENEMENTS
    # --------------------------------

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

            # Bouton START
            if not game_started and start_button.collidepoint(event.pos):
                game_started = True
                spawn_counter = 0

            # Bouton REPLAY : redémarre immédiatement la partie
            if replay_button.collidepoint(event.pos):
                reset_game()


    # --------------------------------
    # DECOR
    # --------------------------------

    screen.blit(bg_img, (0, 0))
    world.draw()


    # --------------------------------
    # JEU ACTIF
    # --------------------------------

    if game_started:

        # Création des objets qui tombent
        spawn_counter += 1

        # Un nouvel objet environ toutes les 60 images
        if spawn_counter > 60:

            x = random.randint(0, screen_width - object_size)

            # 1 = manette
            # 2 = devoir
            object_choice = random.randint(1, 2)

            if object_choice == 1:
                object_img = manette_img
                object_type = "manette"
            else:
                object_img = devoir_img
                object_type = "devoir"

            object_rect = object_img.get_rect(topleft=(x, 0))

            falling_objects.append(
                [object_rect, object_img, object_type]
            )

            spawn_counter = 0


        # Faire tomber et dessiner les objets
        for obj in falling_objects:
            obj[0].y += 5
            screen.blit(obj[1], obj[0])


        # Joueur
        player.update()


        # Collisions avec les objets
        for obj in falling_objects[:]:

            if player.rect.colliderect(obj[0]):

                # Attraper une manette = +1
                if obj[2] == "manette":
                    score += 1

                # Attraper un devoir = -1
                if obj[2] == "devoir":
                    score -= 1

                falling_objects.remove(obj)


        # Les objets arrivés en bas disparaissent sans modifier le score
        for obj in falling_objects[:]:

            if obj[0].top > screen_height:
                falling_objects.remove(obj)

    else:
        # Avant START : le joueur reste affiché mais ne bouge pas.
        screen.blit(player.image, player.rect)
        pygame.draw.rect(screen, (255, 255, 255), player.rect, 2)


    # --------------------------------
    # SCORE + REPLAY
    # --------------------------------

    score_text = font.render(
        "Score : " + str(score),
        True,
        (255, 255, 255)
    )

    screen.blit(score_text, (20, 20))
    draw_button(replay_button, "REPLAY")


    # --------------------------------
    # ÉCRAN DE DÉBUT GRISÉ + START
    # --------------------------------

    if not game_started:

        # Voile gris semi-transparent sur tout le jeu
        gray_overlay = pygame.Surface((screen_width, screen_height), pygame.SRCALPHA)
        gray_overlay.fill((60, 60, 60, 165))
        screen.blit(gray_overlay, (0, 0))

        # Le bouton START reste net au-dessus du voile
        draw_button(start_button, "START")


    pygame.display.update()


pygame.quit()
