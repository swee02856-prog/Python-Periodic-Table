import periodictable
import pygame

pygame.init()

window = pygame.display.set_mode((1200, 500))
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

    # Column 4B
    Element("Ce", 3, 8, (162, 221, 222)),
    Element("Th", 3, 9, (255, 219, 156)),

    # Column 5
    Element("V", 4, 3, (252, 227, 255)),
    Element("Nb", 4, 4, (252, 227, 255)),
    Element("Ta", 4, 5, (252, 227, 255)),
    Element("Db", 4, 6, (252, 227, 255)),

    # Column 5B
    Element("Pr", 4, 8, (162, 221, 222)),
    Element("Pa", 4, 9, (255, 219, 156)),

    # Column 6
    Element("Cr", 5, 3, (252, 227, 255)),
    Element("Mo", 5, 4, (252, 227, 255)),
    Element("W", 5, 5, (252, 227, 255)),
    Element("Sg", 5, 6, (252, 227, 255)),

    # Column 6B
    Element("Nd", 5, 8, (162, 221, 222)),
    Element("U", 5, 9, (255, 219, 156)),

    # Column 7
    Element("Mn", 6, 3, (252, 227, 255)),
    Element("Tc", 6, 5, (252, 227, 255)),
    Element("Re", 6, 4, (252, 227, 255)),
    Element("Bh", 6, 6, (252, 227, 255)),

    # Column 7B
    Element("Pm", 6, 8, (162, 221, 222)),
    Element("Np", 6, 9, (255, 219, 156)),

    # Column 8
    Element("Fe", 7, 3, (252, 227, 255)),
    Element("Ru", 7, 4, (252, 227, 255)),
    Element("Os", 7, 5, (252, 227, 255)),
    Element("Hs", 7, 6, (252, 227, 255)),

    # Column 8B
    Element("Sm", 7, 8, (162, 221, 222)),
    Element("Pu", 7, 9, (255, 219, 156)),

    # Column 9
    Element("Co", 8, 3, (252, 227, 255)),
    Element("Rh", 8, 4, (252, 227, 255)),
    Element("Ir", 8, 5, (252, 227, 255)),
    Element("Mt", 8, 6, (225, 225, 225)),

    # Column 9B
    Element("Eu", 8, 8, (162, 221, 222)),
    Element("Am", 8, 9, (255, 219, 156)),

    # Column 10
    Element("Ni", 9, 3, (252, 227, 255)),
    Element("Pd", 9, 4, (252, 227, 255)),
    Element("Pt", 9, 5, (252, 227, 255)),
    Element("Ds", 9, 6, (225, 225, 225)),

    # Column 10B
    Element("Gd", 9, 8, (162, 221, 222)),
    Element("Cm", 9, 9, (255, 219, 156)),

    # Column 11
    Element("Cu", 10, 3, (252, 227, 255)),
    Element("Ag", 10, 4, (252, 227, 255)),
    Element("Au", 10, 5, (252, 227, 255)),
    Element("Rg", 10, 6, (225, 225, 225)),

    # Column 11B
    Element("Tb", 10, 8, (162, 221, 222)),
    Element("Bk", 10, 9, (255, 219, 156)),

    # Column 12
    Element("Zn", 11, 3, (252, 227, 255)),
    Element("Cd", 11, 4, (252, 227, 255)),
    Element("Hg", 11, 5, (252, 227, 255)),
    Element("Cn", 11, 6, (225, 225, 225)),

    # Column 12B
    Element("Dy", 11, 8, (162, 221, 222)),
    Element("Cf", 11, 9, (255, 219, 156)),

    # Column 13
    Element("B", 12, 1, (255, 241, 150)),
    Element("Al", 12, 2, (128, 255, 134)),
    Element("Ga", 12, 3, (128, 255, 134)),
    Element("In", 12, 4, (128, 255, 134)),
    Element("Tl", 12, 5, (128, 255, 134)),
    Element("Nh", 12, 6, (225, 225, 225)),

    # Column 13B
    Element("Ho", 12, 8, (162, 221, 222)),
    Element("Es", 12, 9, (255, 219, 156)),

    # Column 14
    Element("C", 13, 1, (0, 234, 255)),
    Element("Si", 13, 2, (255, 241, 150)),
    Element("Ge", 13, 3, (255, 241, 150)),
    Element("Sn", 13, 4, (128, 255, 134)),
    Element("Pb", 13, 5, (128, 255, 134)),
    Element("Fl", 13, 6, (225, 225, 225)),

    # Column 14B
    Element("Er", 13, 8, (162, 221, 222)),
    Element("Fm", 13, 9, (255, 219, 156)),

    # Column 15
    Element("N", 14, 1, (0, 234, 255)),
    Element("P", 14, 2, (0, 234, 255)),
    Element("As", 14, 3, (255, 241, 150)),
    Element("Sb", 14, 4, (255, 241, 150)),
    Element("Bi", 14, 5, (128, 255, 134)),
    Element("Mc", 14, 6, (225, 225, 225)),

    # Column 15B
    Element("Tm", 14, 8, (162, 221, 222)),
    Element("Md", 14, 9, (255, 219, 156)),

    # Column 16
    Element("O", 15, 1, (0, 234, 255)),
    Element("S", 15, 2, (0, 234, 255)),
    Element("Se", 15, 3, (0, 234, 255)),
    Element("Te", 15, 4, (255, 241, 150)),
    Element("Po", 15, 5, (128, 255, 134)),
    Element("Lv", 15, 6, (225, 225, 225)),

    # Column 16B
    Element("Yb", 15, 8, (162, 221, 222)),
    Element("No", 15, 9, (255, 219, 156)),

    # Column 17
    Element("F", 16, 1, (0, 234, 255)),
    Element("Cl", 16, 2, (0, 234, 255)),
    Element("Br", 16, 3, (0, 234, 255)),
    Element("I", 16, 4, (0, 234, 255)),
    Element("At", 16, 5, (128, 255, 134)),
    Element("Ts", 16, 6, (225, 225, 225)),

    # Column 17B
    Element("Lu", 16, 8, (162, 221, 222)),
    Element("Lr", 16, 9, (255, 219, 156)),

    # Column 18
    Element("He", 17, 0, (255, 92, 92)),
    Element("Ne", 17, 1, (255, 92, 92)),
    Element("Ar", 17, 2, (255, 92, 92)),
    Element("Kr", 17, 3, (255, 92, 92)),
    Element("Xe", 17, 4, (255, 92, 92)),
    Element("Rn", 17, 5, (255, 92, 92)),
    Element("Og", 17, 6, (225, 225, 225)),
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