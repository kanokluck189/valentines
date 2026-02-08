import pygame
import sys
from story import story

pygame.init()

WIDTH, HEIGHT = 900, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Cat Love Story ❤️")

font = pygame.font.Font("assets/NotoSansThai-Regular.ttf", 26)
big_font = pygame.font.Font("assets/NotoSansThai-Regular.ttf", 34)

clock = pygame.time.Clock()
current_scene = "start"

###################################
# IMAGE CACHE
###################################

image_cache = {}

def load_image(name, size=None):
    if name not in image_cache:
        img = pygame.image.load(f"assets/{name}").convert_alpha()

        if size:
            img = pygame.transform.scale(img, size)

        image_cache[name] = img

    return image_cache[name]

###################################
# TEXT WRAP
###################################

def draw_text_wrapped(text, x, y, font, max_width=540):

    words = text.split(' ')
    lines = []
    current = ""

    for word in words:
        test = current + word + " "
        if font.size(test)[0] <= max_width:
            current = test
        else:
            lines.append(current)
            current = word + " "

    lines.append(current)

    for i, line in enumerate(lines):
        img = font.render(line, True, (40,40,40))
        screen.blit(img, (x, y + i*30))

###################################
# BUTTON
###################################

def draw_button(text, rect, mouse):

    color = (255,182,193)  # pastel pink

    if rect.collidepoint(mouse):
        color = (255,150,170)

    pygame.draw.rect(screen, color, rect, border_radius=20)

    label = font.render(text, True, (255,255,255))
    screen.blit(label, (rect.x+12, rect.y+8))

###################################
# LOOP
###################################

while True:

    mouse = pygame.mouse.get_pos()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:

            scene = story[current_scene]

            for i, choice in enumerate(scene["choices"]):
                rect = pygame.Rect(560, 380 + i*50, 280, 40)

                if rect.collidepoint(mouse):
                    current_scene = choice[1]

    #################################

    scene = story[current_scene]

    left_cat = load_image(scene["left_sprite"], (260,320)).copy()
    right_cat = load_image(scene["right_sprite"], (260,320)).copy()

    #################################
    # HIGHLIGHT SPEAKER
    #################################

    if scene["side"] == "left":
        left_cat.set_alpha(255)
        right_cat.set_alpha(90)

    elif scene["side"] == "right":
        right_cat.set_alpha(255)
        left_cat.set_alpha(90)

    #################################
    # DRAW
    #################################

    # ⭐ White background
    screen.fill((255,255,255))

    # shadow ใต้ตัวละคร (ทำให้ดูแพงขึ้น)
    pygame.draw.ellipse(screen, (230,230,230), (110,420,200,30))
    pygame.draw.ellipse(screen, (230,230,230), (610,420,200,30))

    screen.blit(left_cat, (80,100))
    screen.blit(right_cat, (560,100))

    #################################
    # DIALOG BOX (minimal)
    #################################

    pygame.draw.rect(screen, (245,245,245),
                     (0,350,900,150))

    pygame.draw.line(screen, (220,220,220),
                     (0,350),(900,350),2)

    # speaker
    name = big_font.render(scene["speaker"], True, (20,20,20))
    screen.blit(name, (20,360))

    # text
    draw_text_wrapped(scene["text"], 20, 400, font)

    # choices
    for i, choice in enumerate(scene["choices"]):
        rect = pygame.Rect(560, 370 + i*50, 280, 40)
        draw_button(choice[0], rect, mouse)

    pygame.display.update()
    clock.tick(60)
