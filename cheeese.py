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

#creates a button that the counter works with - done
class Button:
    def __init__(self, x, y, width, height, color, text=""):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.text = text

    def clicked(self, pos):
        return self.rect.collidepoint(pos)

    def draw(self, screen, font):
        pygame.draw.rect(screen, self.color, self.rect)
        # this code adds a text to be on the square
        text_surface = font.render(self.text,True,(255, 255, 255))
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

#create a game that works in fullscreen - done
def main():
    pygame.init()
#creating a screen 
    pygame.display.set_caption("Cheese Factory")
    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 50)

    running = True
#object creation here
    background = pygame.Color(30, 30, 30) #current background color is grey
    counter = Counter()
    button = Button(885, 465, 150, 150, (0, 200, 0), "Cheese")
#events/clickable buttons
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if button.clicked(event.pos):
                        counter.increase()
#draw everything area
        screen.fill(background) #background
        button.draw(screen, font) # button
        counter.draw(screen, font) #counter 
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()