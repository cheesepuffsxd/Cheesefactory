import pygame
import sys

#create a counter on screen - done
class Counter:
    def __init__(self, start_value=0, label="Count"):
        self.value = start_value
        self.label = label

    def increase(self, amount=1):
        self.value += amount

    def decrease(self, amount=1):
        self.value -= amount

    def draw(self, screen, font,x , y):
        text = font.render( f"{self.label}: {self.value}", True, (255, 255, 255) )
        screen.blit(text, (x, y))

#creates a button that the counter works with - done
class Button:
    def __init__(self, x, y, width, height, color, text=""):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.text = text

    def clicked(self, pos):
        return self.rect.collidepoint(pos)

    def draw(self, screen, font, x, y):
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
    screen_width = screen.get_width()
    screen_height = screen.get_height()
    background = pygame.Color(30, 30, 30) #current background color is grey
    cheese_counter = Counter(label="Cheese")
    milk_counter = Counter(label="Milk")
    milk_button = Button(885, 465, 150, 150, (0, 200, 0), "Milk")
    cheese_button = Button(1100, 465, 150, 150,(0,0,200), "Cheese")
    money_counter = Counter(label="Money")
    max_money_buttons = 5
    Money_button_count = 1
    money_buttons = []
    money_slots = []
    for i in range(max_money_buttons):
        money_buttons.append(Button(1325, 200 + (i * 170), 150, 150,(200, 150, 0),f"Sell {i+1}"))
        money_slots.append({"active": False,"timer": 0})
    sell_active = False
    sell_timer = 0
#upgrade variable creation
    milk_click_power = 1
    milk_upgrade_cost = 20
    milk_upgrade_button = Button(1550, 200, 250, 80, (150, 0, 150), "Milk +1 ($20)")
    sell_upgrade_cost = 50

    money_upgrade_button = Button(1550, 500, 250, 80, (200, 100, 0), "Extra Seller ($50)")
#events/clickable buttons
    
    while running:
        current_time = pygame.time.get_ticks()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if milk_button.clicked(event.pos):
                        milk_counter.increase(milk_click_power)

                if cheese_button.clicked(event.pos):
                    if milk_counter.value >= 10:
                        milk_counter.decrease(10)
                        cheese_counter.increase(1)
#this code is for when clicking the upgreade button handles the addition of more money sellers
                if money_upgrade_button.clicked(event.pos):

                    if (money_counter.value >= sell_upgrade_cost and Money_button_count < max_money_buttons):

                        money_counter.decrease(sell_upgrade_cost)

                        Money_button_count += 1

                        sell_upgrade_cost = int(sell_upgrade_cost * 2)

                        money_upgrade_button.text = (f"Extra Seller (${sell_upgrade_cost})")

                for i in range(Money_button_count):

                    if money_buttons[i].clicked(event.pos):
                        slot = money_slots[i]

                        if not slot["active"] and cheese_counter.value >= 1:

                            cheese_counter.decrease(1)

                            slot["active"] = True
                            slot["timer"] = current_time

                            money_buttons[i].color = (200, 0, 0)

#handles the upgrade system in the while running
                if milk_upgrade_button.clicked(event.pos):
                    if money_counter.value >= milk_upgrade_cost:
                        money_counter.decrease(milk_upgrade_cost)

                        milk_click_power += 1

                        milk_upgrade_cost = int(milk_upgrade_cost * 1.5)

                        milk_upgrade_button.text = (f"Milk +1 (${milk_upgrade_cost})")

    
                for i in range(Money_button_count):

                    slot = money_slots[i]

                    if slot["active"]:
                        time_left = max(0,10 - (current_time - slot["timer"]) // 1000)
                        money_buttons[i].text = f"{time_left}s"

                        if current_time - slot["timer"] >= 10000:
                            money_counter.increase(10)
                            slot["active"] = False
                            money_buttons[i].color = (200, 150, 0)
                            money_buttons[i].text = f"Sell {i+1}"

#draw everything area
#counter draws with associated buttons
        screen.fill(background) #background
        milk_button.draw(screen, font, 20, 80) # button milk
        cheese_button.draw(screen, font, 20,80) # button  cheese
        milk_counter.draw(screen, font, 20, 20) #counter milk
        cheese_counter.draw(screen,font, 20, 80) # counter  cheese
        for i in range(Money_button_count):
            money_buttons[i].draw(screen, font, 0, 0) #draws money buttons
        money_counter.draw(screen, font, 20, 140) #money counter

#draws for the upgrade area
        Upgrade__panel_rectangle = pygame.Rect(1500, 100, 350, 800)
        pygame.draw.rect(screen, (50, 50, 50), Upgrade__panel_rectangle)
        Upgrade_title = font.render("UPGRADES", True, (255, 255, 255))
        screen.blit (Upgrade_title,(1500, 120))
        Upgrade_bonuses_text = font.render(f"Milk/click: {milk_click_power}", True, (255, 255, 255))
        screen.blit(Upgrade_bonuses_text, (1520, 320))
        milk_upgrade_button.draw(screen, font, 0, 0)
        
        money_upgrade_button.draw(screen, font, 0, 0) # money upgrade button
        seller_text = font.render(f"sellers: {Money_button_count}/{max_money_buttons}", True, (255, 255, 255))
        screen.blit(seller_text, (1520, 620)) #draws the money sellers


#keep these at bottom
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()