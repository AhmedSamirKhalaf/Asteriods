import pygame , constants , sys
def main():
    print("Hello from asteriods!")
    print(f"the height of the screen is {constants.SCREEN_HEIGHT}")
    print(f"the width of the screen is {constants.SCREEN_WIDTH}")
    pygame.init()
    pygame.display.set_caption("ASTERIODS")
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
        surface = pygame.display.set_mode((constants.SCREEN_WIDTH,constants.SCREEN_HEIGHT))
        surface.fill((0,0,0))
        pygame.display.flip()
        
        
        
        
        
      
if __name__ == "__main__":
    main()
