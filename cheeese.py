import pygame
import sys



#create the screen/ fullscreen 
#create the game loop with a basic background
#create a tracker system to display a increasable number on the screen in corner
#create an interactable button on the screen



def main():
    pygame.init()
    pygame.display.set_caption("Cheese Factory")
    clock = pygame.time.Clock()
    dt = 0 
    screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
    resolution = screen.get_size()
    running = True
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
                self.running = False

        if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
        # game logic
        # render and display
        black = pygame.Color(0,0,0)
        screen.fill(black)
        pygame.display.flip()
        dt = clock.tick(12)
    pygame.quit()


if __name__ == "__main__":
    main()