from src.pygame.draw_text import draw_text
import pygame
import sys
pygame.init()
pygame.font.init()
# Fonts
font = pygame.font.Font(None, 48)
small_font = pygame.font.Font(None, 32)


# Dark theme colors
BG_COLOR = (18, 18, 30)
TEXT_COLOR = (240, 240, 255)
BUTTON_COLOR = (30, 215, 96)      # Neon green
BUTTON_TEXT_COLOR = (18, 18, 30)
BORDER_COLOR = (0, 210, 255)      # Neon blue


def end_screen(WIDTH, HEIGHT, screen):
    """Display end screen with Restart and Quit, and return a choice string."""

    title_font = pygame.font.Font(None, 64)
    button_font = pygame.font.Font(None, 40)

    # Button definitions
    buttons = {
        "Restart": {"rect": pygame.Rect(WIDTH//2 - 100,
                                        HEIGHT//2 - 40, 200, 50), "outcome": "restart"},
        "Quit": {"rect": pygame.Rect(WIDTH//2 - 100,
                                     HEIGHT//2 + 30, 200, 50), "outcome": "quit"},
    }

    while True:
        screen.fill(BG_COLOR)
        draw_text("You escaped!", title_font, TEXT_COLOR, screen, WIDTH//2, HEIGHT//2 - 120)

        for text, data in buttons.items():
            rect = data["rect"]
            # Draw button with neon border
            pygame.draw.rect(screen, BUTTON_COLOR, rect, border_radius=12)
            pygame.draw.rect(screen, BORDER_COLOR, rect, width=4, border_radius=12)
            draw_text(text, button_font, BUTTON_TEXT_COLOR, screen, rect.centerx, rect.centery)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_pos = pygame.mouse.get_pos()
                for text, data in buttons.items():
                    if data["rect"].collidepoint(mouse_pos):
                        return data["outcome"]