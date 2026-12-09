import periodictable
import pygame

pygame.init()

window = pygame.display.set_mode((1000, 600))
pygame.display.set_caption("Periodic Table")

ElementSymbolFont = pygame.font.Font(None, 60)
ElementNameNormalFont = pygame.font.Font(None, 35)
ElementNameSmallerFont = pygame.font.Font(None, 25)
ElementAtomicMassFont = pygame.font.Font(None, 35)
ElementNumberFont = pygame.font.Font(None, 35)

clicked_element = None

class Element:
    def __init__(self, symbol, x, y, color):
        self.element = periodictable.elements.symbol(symbol)
        self.rect = pygame.Rect(x, y, 75, 75)
        
        self.icon = pygame.Surface((75, 75))
        self.icon.fill(color)
        self.icon.set_alpha(128)

        self.ui = pygame.Surface((120, 120))
        self.ui.fill(color)

        self.name = self.element.name
        self.symbol = self.element.symbol
        self.number = self.element.number
        self.mass = round(self.element.mass, 3)
    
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
        window.blit(NumberText, (self.rect.x + 3, self.rect.y))

    def draw_ui(self, window):
        global clicked_element

        MassText = ElementAtomicMassFont.render(str(self.mass), True, (0, 140, 255))
        RegularNameText = ElementNameNormalFont.render(self.name, True, (0, 140, 255))
        SmallerNameText = ElementNameSmallerFont.render(self.name, True, (0, 140, 255))
        NumberText = ElementNumberFont.render(str(self.number), True, (0, 140, 255))
        SymbolText = ElementSymbolFont.render(self.symbol, True, (0, 140, 255))

        if clicked_element == self:
            window.blit(self.ui, self.rect)
            window.blit(SymbolText, (self.rect.x + 30, self.rect.y + 20))
            window.blit(NumberText, (self.rect.x + 5, self.rect.y + 5))
            window.blit(MassText, (self.rect.x+3, self.rect.y+90))
            if len(self.name) >= 13:
                window.blit(SmallerNameText, (self.rect.x + 5, self.rect.y + 60))
            elif len(self.name) >= 9:
                window.blit(SmallerNameText, (self.rect.x + 20, self.rect.y + 60))
            else:
                window.blit(RegularNameText, (self.rect.x + 10, self.rect.y + 60))

Elements = [
    Element("He", 25, 20,(0, 234, 255)),
    Element("Li", 25, 105,(199, 255, 250)),
    Element("Na", 25, 180, (199, 255, 250)),
    Element("K", 25, 255, (199, 255, 250)),
    Element("Rb", 25, 330, (199, 255, 250)),
    Element("Cs", 25, 405, (199, 255, 250)),
    Element("Fr", 25, 480, (199, 255, 250)),

    Element("Be", 110, 105, (255, 199, 199)),
    Element("Mg", 110, 180, (255, 199, 199)),
    Element("Ca", 110, 255, (255, 199, 199)),
    Element("Sr", 110, 330, (255, 199, 199)),
    Element("Ba", 110, 405, (255, 199, 199)),
    Element("Ra", 110, 480, (255, 199, 199)),

    Element("Sc", 195, 105, (252, 227, 255)),
    Element("Y", 195, 180, (252, 227, 255)),
    Element("Ti", 195, 255, (252, 227, 255)),
    Element("Zr", 195, 330, (252, 227, 255)),
    Element("Hf", 195, 405, (252, 227, 255)),
    Element("Rf", 195, 480, (252, 227, 255)),
]

ProgramRunning = True
while ProgramRunning:
    for event in pygame.event.get():
        mousepos = pygame.mouse.get_pos()
        if event.type == pygame.QUIT:
            ProgramRunning = False
    
        if event.type == pygame.MOUSEBUTTONDOWN:
            for element in Elements:
                if element.rect.collidepoint(event.pos):
                    if clicked_element == element:
                        clicked_element = None
                    else:
                        clicked_element = element

    window.fill((255, 255, 255))

    for element in Elements:
        element.draw(window)

    for element in Elements:
        element.draw_ui(window)
        
    pygame.display.update()
pygame.quit()