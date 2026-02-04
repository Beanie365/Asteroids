import pygame
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from logger import log_state
from player import Player
from circleshape import *
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event
from shot import *
import sys
def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    game_clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids= pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable,drawable)
    Asteroid.containers = (asteroids,updatable,drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots,updatable,drawable)

    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    field = AsteroidField()
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        game_clock.tick(60)
        dt = game_clock.tick(60)/1000
        updatable.update(dt)
        for rock in asteroids:
            player_collide = rock.collides_with(player)
            if player_collide==True:
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
            for shot in shots:
                shot_collide = rock.collides_with(shot)
                if shot_collide==True:
                    log_event("asteroid_shot")
                    rock.split()
                    pygame.sprite.Sprite.kill(shot)
        for each in drawable:
            each.draw(screen)
        pygame.display.flip()
        

if __name__ == "__main__":
    main()