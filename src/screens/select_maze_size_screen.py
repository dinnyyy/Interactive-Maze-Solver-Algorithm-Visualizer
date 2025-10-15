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

def select_maze_size(WIDTH, HEIGHT, screen, game_state=None):
    """Display start screen with buttons for Small / Medium / Large / Custom grid sizes (square grids)."""

    button_font = pygame.font.Font(None, 40)
    input_font = pygame.font.Font(None, 32)
    sub_font = pygame.font.Font(None, 20)

    # Button definitions
    buttons = {
        "Small":  {"rect": pygame.Rect(WIDTH//2 - 100, HEIGHT//2 - 150, 200, 50), "size": 15},
        "Medium": {"rect": pygame.Rect(WIDTH//2 - 100, HEIGHT//2 - 75, 200, 50), "size": 31},
        "Large":  {"rect": pygame.Rect(WIDTH//2 - 100, HEIGHT//2, 200, 50), "size": 51},
        "Custom": {"rect": pygame.Rect(WIDTH//2 - 100, HEIGHT//2 + 75, 200, 50), "size": None},
    }

    custom_mode = False
    custom_input = ""
    error_msg = ""

    while True:
        screen.fill(BG_COLOR)

        if not custom_mode:
            # Normal button selection mode
            draw_text("Choose Grid Size:", font, TEXT_COLOR, screen, WIDTH//2, HEIGHT//4)

            for text, data in buttons.items():
                rect = data["rect"]
                pygame.draw.rect(screen, BUTTON_COLOR, rect, border_radius=12)
                pygame.draw.rect(screen, BORDER_COLOR, rect, width=4, border_radius=12)
                draw_text(text, button_font, BUTTON_TEXT_COLOR, screen, rect.centerx, rect.centery)

        else:
            # Custom input mode
            draw_text("Enter Grid Size (n x n):", font, TEXT_COLOR, screen, WIDTH//2, HEIGHT//3)
            draw_text("Must be odd", sub_font, TEXT_COLOR, screen, WIDTH//2, HEIGHT//3+75)
            draw_text(custom_input, input_font, TEXT_COLOR, screen, WIDTH//2, HEIGHT//2)

        if error_msg:
            draw_text(error_msg, sub_font, (255, 100, 100), screen, WIDTH//2, HEIGHT//2 + 50)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if not custom_mode:
                # Handle button clicks
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    mouse_pos = pygame.mouse.get_pos()
                    for text, data in buttons.items():
                        if data["rect"].collidepoint(mouse_pos):
                            if text == "Custom":
                                custom_mode = True
                            else:
                                n = data["size"]
                                return n, n  # return (rows, cols)

            else:
                # Handle custom numeric input
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN and custom_input:
                        n = int(custom_input)
                        if n < 3:
                            error_msg = "Size must be at least 3"
                        elif n % 2 == 0:
                            error_msg = "Size must be odd"
                        else:
                            return n, n  # square grid
                    elif event.key == pygame.K_BACKSPACE:
                        custom_input = custom_input[:-1]
                        error_msg = ""
                    elif event.unicode.isdigit():
                        custom_input += event.unicode
                        error_msg = ""
