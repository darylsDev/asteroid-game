import pygame
import sys
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    running = True

    #define sprite groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    #set container attributes for Player
    Player.containers = (updatable, drawable)

    #define asteroid groups
    asteroids = pygame.sprite.Group()

    #set container attributes for Asteroid and AsteroidField
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable)

    #define shots group
    shots = pygame.sprite.Group()
    
    #set container attributes for Shot
    Shot.containers = (updatable, drawable, shots)

    #instantiate game objects: asteroid field and player
    field = AsteroidField()                                
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while running:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        dt = clock.tick(60) / 1000.0
        updatable.update(dt)
        for obj in asteroids:
            if obj.collides_with(player):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()  
            for shot in shots:
                if obj.collides_with(shot):
                    log_event("asteroid_shot")
                    obj.split()
                    shot.kill()
        screen.fill("black")
        for obj in drawable:
            obj.draw(screen)
            

        pygame.display.flip()


if __name__ == "__main__":
    main()
