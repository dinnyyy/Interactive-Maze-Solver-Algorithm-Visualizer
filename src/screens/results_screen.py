from src.pygame.end_screen import end_screen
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

def results_screen(WIDTH, HEIGHT, screen, race_data):
    button_font = pygame.font.Font(None, 40)

    custom_input = ""
    error_msg = ""
    
    while True:
        screen.fill(BG_COLOR)
        draw_text("And the winner is...", font, TEXT_COLOR, screen, 250, 50)

        # Continue button
        button_width = 150
        next_button_rect = pygame.Rect((WIDTH - button_width)-30, 30, button_width, 40)
        pygame.draw.rect(screen, BUTTON_COLOR, next_button_rect, border_radius=8)
        pygame.draw.rect(screen, BORDER_COLOR, next_button_rect, width=2, border_radius=8)
            
        next_text = button_font.render("Continue", True, BUTTON_TEXT_COLOR)
        text_x = next_button_rect.centerx - next_text.get_width() // 2
        text_y = next_button_rect.centery - next_text.get_height() // 2
        screen.blit(next_text, (text_x, text_y))

        # display data
        ticker = 1
        scores_height = 100
        FIRST_COLOR  = (230, 180, 60)    # Soft gold
        SECOND_COLOR = (180, 180, 200)   # Cool silver
        THIRD_COLOR  = (180, 110, 60)    # Warm bronze
        FOURTH_COLOR = (90, 90, 110)     # Neutral slate gray
        RANK_COLORS = [FIRST_COLOR, SECOND_COLOR, THIRD_COLOR, FOURTH_COLOR]

        scores = []
        for algo in race_data:
            scores.append((algo["algorithm"]["display"], algo["time_completed"]))

        scores.sort(key=lambda x: x[1])
        x_rank = 100
        x_name = 160
        y_start = scores_height
        line_spacing = 80

        # calculate max width of algorithm names to align times
        max_name_width = max(font.size(score[0])[0] for score in scores)
        x_time = x_name + max_name_width + 20  # 40px padding after name

        ticker = 1
        for score in scores:
            y = y_start + ticker * line_spacing
            colour = RANK_COLORS[ticker - 1]

            rank_text = small_font.render(f"{ticker}.", True, colour)
            name_text = small_font.render(score[0], True, colour)
            time_text = small_font.render(f"{round(score[1],4)} milliseconds", True, colour)

            # draw each part at fixed columns
            screen.blit(rank_text, (x_rank, y))
            screen.blit(name_text, (x_name, y))
            screen.blit(time_text, (x_time, y))

            ticker += 1


        pygame.display.flip()
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    waiting = False
                elif event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_ESCAPE, pygame.K_SPACE, pygame.K_RETURN):
                        waiting = False
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        mouse_pos = pygame.mouse.get_pos()
                        if next_button_rect.collidepoint(mouse_pos):
                            original_width, original_height = 750, 750 
                            screen = pygame.display.set_mode((original_width, original_height))
                            choice = end_screen(original_width, original_height, screen)
                            return choice
        return "quit"
