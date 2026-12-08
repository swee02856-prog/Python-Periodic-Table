import periodictable
import pygame

pygame.init()

window = pygame.display.set_mode((1000, 600))
pygame.display.set_caption("Periodic Table")

ElementSymbolFont = pygame.font.Font(None, 60)
ElementNameFont = pygame.font.Font(None, 35)
ElementAtomicMassFont = pygame.font.Font(None, 35)
ElementNumberFont = pygame.font.Font(None, 35)

# HELIUM
Helium = periodictable.H
HeliumIconRect = pygame.rect.Rect((100, 50, 75, 75))
HeliumIcon = pygame.surface.Surface((75, 75))
HeliumIcon.fill((0, 234, 255))
HeliumIcon.set_alpha(128)

HeliumUI = pygame.surface.Surface((150, 150))
HeliumUI.fill((0, 234, 255))
HeliumUI.set_alpha(128)

# LITHIUM
# Lithium = periodictable.Li
# LithiumIconrect = pygame.rect.Rect((100, 150, 75, 75))
# LithiumIcon = pygame.surface.Surface((75, 75))
# LithiumIcon.fill((199, 255, 250))
# LithiumIcon.set_alpha(128)

# LithiumUI = pygame.surface.Surface((150, 150))
# LithiumUI.fill((92, 247, 255))
# LithiumUI.set_alpha(128)

ProgramRunning = True
while ProgramRunning:
    for event in pygame.event.get():
        mousepos = pygame.mouse.get_pos()
        if event.type == pygame.QUIT:
            ProgramRunning = False

    window.fill((255, 255, 255))

    if HeliumIconRect.collidepoint(mousepos):
        window.blit(HeliumUI, HeliumIconRect)
        HeliumNameText = ElementNameFont.render(Helium.name, True, (0, 140, 255))
        HeliumAtomMassText = ElementAtomicMassFont.render(str(Helium.mass), True, (0, 140, 255))
        window.blit(HeliumNameText, (120, 140))
        window.blit(HeliumSymbolText, (155, 100))
        window.blit(HeliumAtomMassText, (140, 170))
        window.blit(HeliumAtomicNumberText, HeliumIconRect)
    else:
        window.blit(HeliumIcon, HeliumIconRect)
        HeliumSymbolText = ElementSymbolFont.render(Helium.symbol, True, (0, 140, 255))
        HeliumAtomicNumberText = ElementNumberFont.render(str(Helium.number), True, (0, 140, 255))
        window.blit(HeliumSymbolText, (120, 70))
        window.blit(HeliumAtomicNumberText, HeliumIconRect)

    # window.blit(LithiumIcon, LithiumIconrect)

    pygame.display.update()
pygame.quit()