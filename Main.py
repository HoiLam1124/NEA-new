from entities import Enemy, Player, Doraemon, Giant
from constant import *
from ui import *

## this the new version updated 27/3.

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Lam's Game")
    clock = pygame.time.Clock()
    player = Player()
    enemies = [
        Enemy(),
        Doraemon(700, 200),
        Giant(300, 400)
    ]
    game_running = True
    game_over = False

    if player.health.current <= 0:
        game_over = True

    #main_menu()

    while game_running:
        screen.fill(BLACK)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_running = False

        game_over = player.health.current <= 0

        keys = pygame.key.get_pressed()
        shift_pressed = keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]

        player.sprint(shift_pressed)

        if not game_over:
            dx = 0
            dy = 0

            if keys[pygame.K_RIGHT]:
                dx += 1
            if keys[pygame.K_LEFT]:
                dx -= 1
            if keys[pygame.K_UP]:
                dy -= 1
            if keys[pygame.K_DOWN]:
                dy += 1

            #if keys[pygame.K_SPACE]:
                #player.attacks[0].perform[player, enemy]

            player.move(dx, dy)

        player.draw_self(screen)
        player.draw_stamina_bar(screen)
        player.draw_health_bar(screen)

        for enemy in enemies:
            if enemy.health.current > 0:
                enemy.draw_self(screen)
                enemy.draw_health_bar(screen)
                enemy.chase(player)

        pygame.display.flip()
        clock.tick(60)
    pygame.quit()



if __name__ == "__main__":
    main()