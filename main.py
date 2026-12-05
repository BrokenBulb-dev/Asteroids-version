import sys

import pygame  # pyright: ignore[reportMissingImports]

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import ASTEROID_MIN_RADIUS, SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption('Asteroids')
    font = pygame.font.Font('freesansbold.ttf', 32)
    score = 0
    str_score = '0'
    score_text = font.render(str_score, True, 'white', 'black')
    score_rect = score_text.get_rect()
    score_rect.center = (SCREEN_WIDTH * 0.01, SCREEN_HEIGHT * 0.03)


    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()


    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (drawable, updatable, shots)


    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f'''Screen width: {SCREEN_WIDTH}
Screen height: {SCREEN_HEIGHT}''')


    clock = pygame.time.Clock()
    dt = 0.0
    ship = Player((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2))
    asteroid_field = AsteroidField()


    while True:
        log_state()
        updatable.update(dt)
        for asteroid in asteroids:
            if asteroid.collides_with(ship):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if asteroid.collides_with(shot):
                    if asteroid.radius <= ASTEROID_MIN_RADIUS:
                        score += 100
                    elif asteroid.radius <= ASTEROID_MIN_RADIUS * 2:
                        score += 50
                    elif asteroid.radius >= ASTEROID_MIN_RADIUS * 3:
                        score += 25
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()
                    str_score = str(score)
                    score_text = font.render(str_score, True, 'white', 'black')

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        screen.blit(score_text, score_rect)
        for sprite in drawable:
            sprite.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000



if __name__ == "__main__":
    main()
