import pygame, constants, sys, player , asteriod , asteroidfield

def main():
    print("Hello from asteroids!")
    print(f"the height of the screen is {constants.SCREEN_HEIGHT}")
    print(f"the width of the screen is {constants.SCREEN_WIDTH}")
    pygame.init()
    pygame.display.set_caption("ASTEROIDS")
    clock = pygame.time.Clock()
    dt = 0

    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    
    
    asteriod.Asteriod.containers = (asteroids, updatable, drawable)
    asteroidfield.AsteroidField.containers = updatable
    asteroid_field = asteroidfield.AsteroidField()
    player.Player.containers = (updatable, drawable)

    
    surface = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))

   
    y = int(constants.SCREEN_HEIGHT / 2)
    x = int(constants.SCREEN_WIDTH / 2)
    player_obj = player.Player(x, y)

    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

        
        surface.fill((0, 0, 0))

        # Update all objects
        updatable.update(dt)

        # Draw all objects
        for thing in drawable:
            thing.draw(surface)

        
        pygame.display.flip()

       
        dt = clock.tick(60)

if __name__ == "__main__":
    main()
