import pygame
import sys

#create a counter on screen - done
class Counter:
    def __init__(self, start_value=0):
        self.value = start_value

    def increase(self, amount=1):
        self.value += amount

    def draw(self, screen, font):
        text = font.render( f"Count: {self.value}", True, (255, 255, 255) )
        screen.blit(text, (20, 20))

#create a game that works in fullscreen
def main():
    pygame.init()
#creating a screen 
    pygame.display.set_caption("Cheese Factory")
    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 50)

    running = True
#object creation here
    counter = Counter()

    button_rect = pygame.Rect(500, 300, 150, 150)
#events/clickable buttons
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
#draw everything area
        background = pygame.Color(30, 30, 30)
        screen.fill(background)

        counter.draw(screen, font) #counter 
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()