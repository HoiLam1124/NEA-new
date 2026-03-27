import pygame
import json
from constant import WHITE

## this the new version updated 27/3.

def main_menu():
    pygame.display.set_caption("Menu")
    screen = pygame.display.set_mode((1000, 400))

    while True:
        screen.fill(WHITE)

        # learn how to blit images for buttons and background


class Button:
    def __init__(self, x, y, width, height, text, color, hover_color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.font = pygame.font.SysFont("Arial", 30)

    def draw(self, screen):
        mouse_pos = pygame.mouse.get_pos()
        current_color = self.hover_color if self.rect.collidepoint(mouse_pos) else self.color

        pygame.draw.rect(screen, current_color, self.rect, border_radius=8)

        text_surf = self.font.render(self.text, True, (255, 255, 255))
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)

    def is_clicked(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            return self.rect.collidepoint(event.pos)
        return False




# --- Save Function ---
def save_game_data(data):
    with open("save_data.json", "w") as f:
        json.dump(data, f, indent=4)
    print("Game Saved!")


# --- The Menu Function ---
def main_menu(current_game_state):
    pygame.display.set_caption("Menu")
    screen = pygame.display.set_mode((1000, 400))

    # Create the buttons
    save_button = Button(400, 100, 200, 50, "Save Game", (50, 150, 50), (80, 200, 80))
    quit_button = Button(400, 200, 200, 50, "Back to Game", (70, 70, 70), (100, 100, 100))

    menu_running = True
    while menu_running:
        screen.fill(WHITE)

        save_button.draw(screen)
        quit_button.draw(screen)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if save_button.is_clicked(event):
                # We use the data passed from main.py
                save_game_data(current_game_state)

            if quit_button.is_clicked(event):
                menu_running = False  # This returns us to the main.py loop

        pygame.display.update()

