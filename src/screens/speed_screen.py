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

def speed_screen(WIDTH, HEIGHT, screen):
    button_font = pygame.font.Font(None, 40)
    input_font = pygame.font.Font(None, 32)
    sub_font = pygame.font.Font(None, 20)

    buttons = {
        "Slow":  {"rect": pygame.Rect(WIDTH//2 - 100, HEIGHT//2 - 150, 200, 50), "label":"slow", "speed":0.12},
        "Medium": {"rect": pygame.Rect(WIDTH//2 - 100, HEIGHT//2 - 75, 200, 50), "label":"medium", "speed":0.06},
        "Fast": {"rect": pygame.Rect(WIDTH//2 - 100, HEIGHT//2, 200, 50), "label":"fast", "speed":0.01},
        "Turbo": {"rect": pygame.Rect(WIDTH//2 - 100, HEIGHT//2+75, 200, 50), "label":"fast", "speed":0.0001}
    }

    custom_input = ""
    error_msg = ""
    
    while True:
        screen.fill(BG_COLOR)
        draw_text("Choose a speed for visualiser:", font, TEXT_COLOR, screen, WIDTH//2, HEIGHT//4)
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
                            # Return both a discrete label and the numeric seconds-per-step
                            return {"label": data.get("label"), "speed": data.get("speed")} 
