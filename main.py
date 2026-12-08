import periodictable
import pygame

pygame.init()

window = pygame.display.set_mode((1000, 600))
pygame.display.set_caption("Periodic Table")

ElementSymbolFont = pygame.font.Font(None, 60)
ElementNameFont = pygame.font.Font(None, 35)
ElementAtomicMassFont = pygame.font.Font(None, 35)
ElementNumberFont = pygame.font.Font(None, 35)

class Element:
    def __init__(self, symbol, x, y, color):
        self.element = periodictable.elements.symbol(symbol)
        self.rect = pygame.Rect(x, y, 75, 75)
        
        self.icon = pygame.Surface((75, 75))
        self.icon.fill(color)
        self.icon.set_alpha(128)

        self.name = self.element.name
        self.symbol = self.element.symbol
        self.number = self.element.number
        self.mass = self.element.mass
    
    def draw(self, window):
        mousepos = pygame.mouse.get_pos()

        if self.rect.collidepoint(mousepos):
            self.icon.set_alpha(255) # set transparency to element UI
        else:
            self.icon.set_alpha(128) # set transparency to element icon
        
        window.blit(self.icon, self.rect)

        SymbolText = ElementSymbolFont.render(self.symbol, True, (0, 140, 255))
        NumberText = ElementNumberFont.render(str(self.number), True, (0, 140, 255))

        window.blit(SymbolText, (self.rect.x + 10, self.rect.y + 20))
        window.blit(NumberText, (self.rect.x + 5, self.rect.y + 5))


Elements = [
    Element("He", 100, 50,(0, 234, 255)),
    Element("Li", 100, 150,(199, 255, 250)),
    Element("Be", 100, 250,(199, 255, 250))
]

ProgramRunning = True
while ProgramRunning:
    for event in pygame.event.get():
        mousepos = pygame.mouse.get_pos()
        if event.type == pygame.QUIT:
            ProgramRunning = False

    window.fill((255, 255, 255))

    for element in Elements:
        element.draw(window)

    pygame.display.update()
pygame.quit()