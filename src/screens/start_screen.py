from src.pygame.draw_text import draw_text
import pygame
import sys
pygame.init()
pygame.font.init()
# Fonts
font = pygame.font.Font(None, 48)
small_font = pygame.font.Font(None, 32)


# Dark theme colors (matching end screen)
BG_COLOR = (18, 18, 30)
TEXT_COLOR = (240, 240, 255)
BUTTON_COLOR = (30, 215, 96)
BUTTON_TEXT_COLOR = (18, 18, 30)
BORDER_COLOR = (0, 210, 255)

def start_screen(WIDTH, HEIGHT, screen):
    pygame.font.init()
    
    button_font = pygame.font.Font(None, 40)
    input_font = pygame.font.Font(None, 32)
    sub_font = pygame.font.Font(None, 20)

    buttons = {
        "Play":  {"rect": pygame.Rect(WIDTH//2 - 100, HEIGHT//2 - 125, 200, 50)},
        "Watch": {"rect": pygame.Rect(WIDTH//2 - 100, HEIGHT//2 - 50, 200, 50)},
        "Race": {"rect": pygame.Rect(WIDTH//2-  100, HEIGHT//2+25, 200, 50)}
    }

    custom_input = ""
    error_msg = ""
    
    while True:
        screen.fill(BG_COLOR)
        draw_text("Choose game mode:", font, TEXT_COLOR, screen, WIDTH//2, HEIGHT//4)
        for text, data in buttons.items():
            rect = data["rect"]
            pygame.draw.rect(screen, BUTTON_COLOR, rect, border_radius=12)
            pygame.draw.rect(screen, BORDER_COLOR, rect, width=4, border_radius=12)
            draw_text(text, button_font, BUTTON_TEXT_COLOR, screen, rect.centerx, rect.centery)
        if error_msg:
            draw_text(error_msg, sub_font, (255, 100, 100), screen, WIDTH//2, HEIGHT//2 + 50)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    mouse_pos = pygame.mouse.get_pos()
                    for text, data in buttons.items():
                        if data["rect"].collidepoint(mouse_pos):
                            return text
