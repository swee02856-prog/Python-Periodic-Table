import periodictable
import pygame

pygame.init()

window = pygame.display.set_mode((1000, 600))
pygame.display.set_caption("Periodic Table")

ElementSymbolFont = pygame.font.Font(None, 32)
ElementNameNormalFont = pygame.font.Font(None, 20)
ElementNameSmallerFont = pygame.font.Font(None, 15)
ElementAtomicMassFont = pygame.font.Font(None, 20)
ElementNumberFont = pygame.font.Font(None, 18)

clicked_element = None
current_slide = 1

class Element:
    def __init__(self, symbol, x, y, color):
        self.element = periodictable.elements.symbol(symbol)
        self.rect = pygame.Rect(x * 43 + 10, y * 43 + 10, 40, 40)
        
        self.icon = pygame.Surface((40, 40))
        self.icon.fill(color)
        self.icon.set_alpha(128)

        self.ui = pygame.Surface((80, 80))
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

        window.blit(SymbolText, (self.rect.x + 5, self.rect.y + 10))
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
            window.blit(SymbolText, (self.rect.x + 8, self.rect.y + 13))
            window.blit(NumberText, (self.rect.x + 2, self.rect.y + 1))
            window.blit(MassText, (self.rect.x+3, self.rect.y+60))
            if len(self.name) >= 13:
                window.blit(SmallerNameText, (self.rect.x + 5, self.rect.y + 40))
            elif len(self.name) >= 9:
                window.blit(SmallerNameText, (self.rect.x + 5, self.rect.y + 40))
            else:
                window.blit(RegularNameText, (self.rect.x + 2, self.rect.y + 40))

ElementSlide1 = [
    # Column 1
    Element("H", 0, 0,(0, 234, 255)),
    Element("Li", 0, 1,(199, 255, 250)),
    Element("Na", 0, 2, (199, 255, 250)),
    Element("K", 0, 3, (199, 255, 250)),
    Element("Rb", 0, 4, (199, 255, 250)),
    Element("Cs", 0, 5, (199, 255, 250)),
    Element("Fr", 0, 6, (199, 255, 250)),

    # Column 2
    Element("Be", 1, 1, (255, 199, 199)),
    Element("Mg", 1, 2, (255, 199, 199)),
    Element("Ca", 1, 3, (255, 199, 199)),
    Element("Sr", 1, 4, (255, 199, 199)),
    Element("Ba", 1, 5, (255, 199, 199)),
    Element("Ra", 1, 6, (255, 199, 199)),

    # Column 3
    Element("Sc", 2, 3, (252, 227, 255)),
    Element("Y", 2, 4, (252, 227, 255)),
    Element("La", 2, 5, (162, 221, 222)),
    Element("Ac", 2, 6, (255, 219, 156)),

    # Column 4
    Element("Ti", 3, 3, (252, 227, 255)),
    Element("Zr", 3, 4, (252, 227, 255)),
    Element("Hf", 3, 5, (252, 227, 255)),
    Element("Rf", 3, 6, (252, 227, 255)),

    # Column 5
    Element("V", 4, 3, (252, 227, 255)),
    Element("Nb", 4, 4, (252, 227, 255)),
    Element("Ta", 4, 5, (252, 227, 255)),
    Element("Db", 4, 6, (252, 227, 255)),

    # Column 6
    Element("Cr", 5, 3, (252, 227, 255)),
    Element("Mo", 5, 4, (252, 227, 255)),
    Element("W", 5, 5, (252, 227, 255)),
    Element("Sg", 5, 6, (252, 227, 255)),

    # Element("Mn", 365, 330, (252, 227, 255)),
    # Element("Tc", 365, 405, (252, 227, 255)),
    # Element("Re", 365, 480, (252, 227, 255)),

    # Element("Bh", 450, 105, (252, 227, 255)),
    # Element("Fe", 450, 180, (252, 227, 255)),
    # Element("Ru", 450, 255, (252, 227, 255)),
    # Element("Os", 450, 330, (252, 227, 255)),
    # Element("Hs", 450, 405, (252, 227, 255)),
    # Element("Co", 450, 480, (252, 227, 255)),

    # Element("Rh", 535, 105, (252, 227, 255)),
    # Element("Ir", 535, 180, (252, 227, 255)),
    # Element("Ni", 535, 255, (252, 227, 255)),
    # Element("Pd", 535, 330, (252, 227, 255)),
    # Element("Pd", 535, 405, (252, 227, 255)),
    # Element("Pt", 535, 480, (252, 227, 255)),

    # Element("Cu", 620, 105, (252, 227, 255)),
    # Element("Ag", 620, 180, (252, 227, 255)),
    # Element("Au", 620, 255, (252, 227, 255)),
    # Element("Zn", 620, 330, (252, 227, 255)),
    # Element("Cd", 620, 405, (252, 227, 255)),
    # Element("Hg", 620, 480, (252, 227, 255)),

    # Element("Mt", 705, 105, (225, 225, 225)),
    # Element("Ds", 705, 180, (225, 225, 225)),
    # Element("Rg", 705, 255, (225, 225, 225)),
    # Element("Cn", 705, 330, (225, 225, 225)),
    # Element("Nh", 705, 405, (225, 225, 225)),
    # Element("Fl", 705, 480, (225, 225, 225)),

    # Element("Mc", 790, 105, (225, 225, 225)),
    # Element("Lv", 790, 180, (225, 225, 225)),
    # Element("Ts", 790, 255, (225, 225, 225)),
    # Element("Og", 790, 330, (225, 225, 225)),
]

ProgramRunning = True
while ProgramRunning:
    for event in pygame.event.get():
        mousepos = pygame.mouse.get_pos()
        if event.type == pygame.QUIT:
            ProgramRunning = False
    
        if event.type == pygame.MOUSEBUTTONDOWN:
            for element in ElementSlide1:
                if element.rect.collidepoint(event.pos):
                    if clicked_element == element:
                        clicked_element = None
                    else:
                        clicked_element = element

    window.fill((255, 255, 255))

    if current_slide == 1:
        for element in ElementSlide1:
            element.draw(window)

        for element in ElementSlide1:
            element.draw_ui(window)
            
    pygame.display.update()
pygame.quit()