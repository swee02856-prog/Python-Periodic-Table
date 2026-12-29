import os
import sys

import periodictable as pt
import pygame


def resource_path(relative_path):
    """Resolve bundled resources both in development and in a PyInstaller build."""
    base_path = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)


pygame.init()
timer = pygame.time.Clock()

window = pygame.display.set_mode((1200, 500))
pygame.display.set_caption("Periodic Table")

ElementSymbolFont = pygame.font.Font(None, 32)
ElementNameNormalFont = pygame.font.Font(None, 20)
ElementNameSmallerFont = pygame.font.Font(None, 15)
ElementAtomicMassFont = pygame.font.Font(None, 20)
ElementNumberFont = pygame.font.Font(None, 18)
ElementDescriptionFont = pygame.font.Font(None, 30)
BiggerTextFont = pygame.font.Font(None, 64)

clicked_element = None
current_slide = 1

class Element:
    def __init__(self, symbol, x, y, color, description):
        self.element = pt.elements.symbol(symbol)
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

        self.description = description
        self.image = pygame.image.load(resource_path(f"assets/{self.number}.png")).convert_alpha()
        self.image = pygame.transform.smoothscale(self.image, (200, 200))
    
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
        
    def draw_description(self, window):
        BigNumberText = BiggerTextFont.render(str(self.number), True, (0, 140, 255))
        if clicked_element == self:
            wrap_text(self.description, ElementDescriptionFont, (0, 140, 255), window, 850, 250, 300)
            window.blit(BigNumberText, (850, 50))
    
    def draw_bohr_model(self, window):
        if clicked_element == self:
            window.blit(self.image, (900, 50))
def wrap_text(text, font, color, surface, x, y, max_width):
    words = text.split(" ")
    lines = []
    current_line = ""

    for word in words:
        test_line = current_line + word + " "

        if font.size(test_line)[0] <= max_width:
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = word + " "
    lines.append(current_line)

    for line in lines: 
        text_surface = font.render(line, True, color)
        surface.blit(text_surface, (x, y))
        y += font.get_height()

# Descriptions for all of the Elements

Hydrogen_Description = f"Hydrogen ({pt.H.symbol}) is the lightest and most abundant element within our universe. It is a colorless, odorless, highly flammable gas that is found in enormous quantities in stars including our sun. Hydrogen is an important component of the chemical compound water (h20) and almost all organic compounds."
Helium_Description = f"Helium ({pt.He.symbol}) is an extremely lightweight, colorless, and odorless gas belonging to the noble gas family. It is chemically unreactive and has the lowest boiling point of any element. Helium is commonly used in balloons, scientific equipment/systems, and specific medical technologies!"
Lithium_Description = f"Lithium ({pt.Li.symbol}) is a soft, silver metal and the lightest solid element. It belongs to the alkali metal family and reacts to water and air. Lithium is very important in rechargable batteries used in portable devices like phones, laptops, electric vehicles."
Beryllium_Description = f"Beryllium ({pt.Be.symbol}) is a lightweight, hard, gray metal with excellent strength. It has a high melting point and is used relatively to resist corrosion. It is used in aerospace grade equipment and vehicles like airplane jets, X-ray's."
Boron_Description = f"Boron ({pt.B.symbol}) is a hard, brittle metalloid that is naturally in minerals and compounds. It has properties between those of metals and nonmetals and is important in materials science. Boron compounds are used in detergents, fertilizers, and certain semiconductor materials"
Carbon_Description = f"Carbon ({pt.C.symbol}) is one of the most important elements for life on our planet. Carbon is found in living organisms, fossil fuels, atmospheric carbon dioxide, and countless chemical compounds. It is also essential in steel production and many industrial materials"
Nitrogen_Description = f"Nitrogen ({pt.N.symbol}) is a colorless, ordorless gas that makes up approximately 78% of Earth's atmosphere. It normally exists as molecules containing two nitrogen atoms and is relatively unreactive under ordinary conditions. Nitrogen is essential for protiens, DNA, and plant growth."
Oxygen_Description = f"Oxygen ({pt.O.symbol}) is a colorless ordorless gas that makes up approximately 21% of Earth's atmosphere. It is essential for aerobic respiration, allowing many living organisms to release energy from food. Oxygen also supports combustion and reacts with many elements to produce oxides."
Fluorine_Description = f"Fluorine ({pt.F.symbol}) is a pale yellow, highly toxic gas and the most reactive of all elements. It is used in toothpaste to prevent cavities and in making non-stick coatings like Teflon."
Neon_Description = f"Neon ({pt.Ne.symbol}) is a colorless, odorless noble gas that is almost completely unreactive. It glows bright reddish-orange when electricity passes through it, which is why it is used in neon signs."
Sodium_Description = f"Sodium ({pt.Na.symbol}) is a soft, silvery alkali metal that reacts violently with water. It is a key part of table salt (NaCl) and is vital for nerve signals in the human body."
Magnesium_Description = f"Magnesium ({pt.Mg.symbol}) is a lightweight, silvery metal that burns with an intensely bright white flame. It is used in lightweight alloys, fireworks, and is essential for muscles and nerves in living things."
Aluminum_Description = f"Aluminum ({pt.Al.symbol}) is a lightweight, silvery metal that resists corrosion. It is the most abundant metal in Earth's crust and is used in cans, aircraft, foil, and building materials."
Silicon_Description = f"Silicon ({pt.Si.symbol}) is a hard, shiny metalloid and the second most abundant element in Earth's crust. It is the foundation of computer chips and solar panels, and is also found in sand and glass."
Phosphorus_Description = f"Phosphorus ({pt.P.symbol}) is a reactive nonmetal that exists in several forms, including white and red. It is essential for DNA, bones, and energy storage in cells, and is used in fertilizers and matches."
Sulfur_Description = f"Sulfur ({pt.S.symbol}) is a bright yellow, brittle nonmetal often found near volcanoes. Many compounds containing it smell like rotten eggs. It is used to make sulfuric acid, fertilizers, and rubber."
Chlorine_Description = f"Chlorine ({pt.Cl.symbol}) is a greenish-yellow, poisonous gas with a sharp smell. It is used to disinfect drinking water and swimming pools, and is part of table salt (NaCl)."
Argon_Description = f"Argon ({pt.Ar.symbol}) is a colorless, odorless noble gas and the third most common gas in Earth's atmosphere. It is very unreactive and is used in light bulbs and in welding to protect metals from air."
Potassium_Description = f"Potassium ({pt.K.symbol}) is a soft, silvery alkali metal that reacts strongly with water. It is vital for nerve function and heart health, and is found in foods like bananas and potatoes."
Calcium_Description = f"Calcium ({pt.Ca.symbol}) is a soft, silvery-gray alkaline earth metal. It is the main building block of bones and teeth, and is also found in limestone, chalk, and seashells."
Scandium_Description = f"Scandium ({pt.Sc.symbol}) is a soft, silvery transition metal that is fairly rare. Adding a little to aluminum makes it much stronger, so it is used in aerospace parts and sports equipment."
Titanium_Description = f"Titanium ({pt.Ti.symbol}) is a strong, lightweight, silvery metal with excellent corrosion resistance. It is used in jet engines, spacecraft, medical implants, and bicycle frames."
Vanadium_Description = f"Vanadium ({pt.V.symbol}) is a hard, silvery-gray transition metal. It is mostly added to steel to make it tougher and more resistant to wear, such as in tools and springs."
Chromium_Description = f"Chromium ({pt.Cr.symbol}) is a hard, shiny, blue-silver metal. It is used for chrome plating and is a key ingredient in stainless steel, which gives steel its resistance to rust."
Manganese_Description = f"Manganese ({pt.Mn.symbol}) is a hard, brittle, silvery metal. It is essential for making steel strong and is also used in batteries. Small amounts are needed by the human body."
Iron_Description = f"Iron ({pt.Fe.symbol}) is a strong, silvery metal and the main ingredient of steel. It makes up much of Earth's core and is needed to carry oxygen in your blood."
Cobalt_Description = f"Cobalt ({pt.Co.symbol}) is a hard, silvery-blue metal that is magnetic. It is used in rechargeable batteries, strong magnets, and produces the deep blue color in glass and ceramics."
Nickel_Description = f"Nickel ({pt.Ni.symbol}) is a silvery-white metal that resists corrosion. It is used in stainless steel, rechargeable batteries, and coins."
Copper_Description = f"Copper ({pt.Cu.symbol}) is a reddish-orange metal and an excellent conductor of heat and electricity. It is widely used in electrical wiring, plumbing, and coins."
Zinc_Description = f"Zinc ({pt.Zn.symbol}) is a bluish-silver metal used to coat steel to prevent rust, a process called galvanizing. It is also needed by the body to fight infections and heal wounds."
Gallium_Description = f"Gallium ({pt.Ga.symbol}) is a soft, silvery metal with a very low melting point, so it can melt in your hand. It is used in LEDs, solar cells, and electronics."
Germanium_Description = f"Germanium ({pt.Ge.symbol}) is a hard, grayish-white metalloid. It was used in early transistors and is now used in fiber optics, infrared lenses, and solar cells."
Arsenic_Description = f"Arsenic ({pt.As.symbol}) is a metalloid that is well known for being poisonous. In tiny amounts it is used in some semiconductors and alloys, and historically in pesticides."
Selenium_Description = f"Selenium ({pt.Se.symbol}) is a nonmetal that is needed in tiny amounts for good health. It is used in glassmaking, solar cells, and electronics, and conducts electricity better in light."
Bromine_Description = f"Bromine ({pt.Br.symbol}) is a reddish-brown liquid at room temperature, one of only two liquid elements. It has a strong smell and is used in flame retardants and water treatment."
Krypton_Description = f"Krypton ({pt.Kr.symbol}) is a colorless, odorless noble gas that is very rare in the atmosphere. It is used in some lighting, photographic flashes, and lasers."
Rubidium_Description = f"Rubidium ({pt.Rb.symbol}) is a soft, silvery alkali metal that reacts explosively with water. It is used in atomic clocks and in scientific research."
Strontium_Description = f"Strontium ({pt.Sr.symbol}) is a soft, silvery alkaline earth metal. Its compounds burn bright red, which makes them useful in fireworks and emergency flares."
Yttrium_Description = f"Yttrium ({pt.Y.symbol}) is a silvery metal that is often grouped with the rare earth elements. It is used in LEDs, lasers, and the red color in old TV screens."
Zirconium_Description = f"Zirconium ({pt.Zr.symbol}) is a strong, silvery metal that resists corrosion and does not absorb many neutrons. It is used in nuclear reactors and chemical equipment."
Niobium_Description = f"Niobium ({pt.Nb.symbol}) is a soft, gray transition metal. It is used in superconducting magnets, such as those in MRI machines, and to strengthen steel for pipelines."
Molybdenum_Description = f"Molybdenum ({pt.Mo.symbol}) is a silvery metal with a very high melting point. It is added to steel to make it strong at high temperatures and is used in jet engines and tools."
Technetium_Description = f"Technetium ({pt.Tc.symbol}) was the first element to be made artificially, and it is radioactive. It is widely used in medical imaging to look inside the human body."
Ruthenium_Description = f"Ruthenium ({pt.Ru.symbol}) is a hard, silvery platinum-group metal. It is used to make electrical contacts more durable and as a catalyst in chemical reactions."
Rhodium_Description = f"Rhodium ({pt.Rh.symbol}) is a rare, shiny, silvery metal and one of the most valuable. It is used in catalytic converters to clean car exhaust and for plating jewelry."
Palladium_Description = f"Palladium ({pt.Pd.symbol}) is a rare, silvery-white metal that can absorb large amounts of hydrogen. It is used in catalytic converters, electronics, and jewelry."
Silver_Description = f"Silver ({pt.Ag.symbol}) is a shiny, white metal that is the best conductor of electricity and heat of all elements. It is used in jewelry, coins, mirrors, and electronics."
Cadmium_Description = f"Cadmium ({pt.Cd.symbol}) is a soft, bluish-white metal that is toxic. It is used in some rechargeable batteries and to give bright colors to paints and plastics."
Indium_Description = f"Indium ({pt.In.symbol}) is a very soft, silvery metal. It is used in touchscreens and flat panel displays, where it forms a clear coating that still conducts electricity."
Tin_Description = f"Tin ({pt.Sn.symbol}) is a soft, silvery metal that resists corrosion. It is used to coat steel food cans and is part of the alloys bronze and solder."
Antimony_Description = f"Antimony ({pt.Sb.symbol}) is a brittle, silvery metalloid. It is used to harden lead in batteries, in flame retardants, and in some semiconductors."
Tellurium_Description = f"Tellurium ({pt.Te.symbol}) is a brittle, silvery-white metalloid that is fairly rare. It is used in solar panels and in alloys to make metals easier to machine."
Iodine_Description = f"Iodine ({pt.I.symbol}) is a dark purple solid that turns directly into a purple vapor when heated. It is essential for the thyroid gland and is used as a disinfectant."
Xenon_Description = f"Xenon ({pt.Xe.symbol}) is a heavy, colorless noble gas that is very rare. It is used in bright car headlights, camera flashes, and ion engines for spacecraft."
Caesium_Description = f"Cesium ({pt.Cs.symbol}) is a very soft, golden-silver alkali metal that reacts explosively with water. It is used in atomic clocks, which are the most accurate timekeepers we have."
Barium_Description = f"Barium ({pt.Ba.symbol}) is a soft, silvery alkaline earth metal. Its compounds give fireworks a green color and are used in medical imaging to see the digestive system."
Lanthanum_Description = f"Lanthanum ({pt.La.symbol}) is a soft, silvery rare earth metal. It is used in camera lenses, rechargeable batteries in hybrid cars, and in making special glass."
Cerium_Description = f"Cerium ({pt.Ce.symbol}) is the most abundant rare earth element. It is a soft, silvery metal used in lighter flints, catalytic converters, and glass polishing."
Praseodymium_Description = f"Praseodymium ({pt.Pr.symbol}) is a soft, silvery rare earth metal. It is used to color glass and ceramics yellow-green and in strong magnets and aircraft engine alloys."
Neodymium_Description = f"Neodymium ({pt.Nd.symbol}) is a silvery rare earth metal. It makes the strongest permanent magnets known, used in headphones, wind turbines, and electric vehicle motors."
Promethium_Description = f"Promethium ({pt.Pm.symbol}) is a rare radioactive rare earth element that does not occur naturally in significant amounts. It has been used in glow-in-the-dark paint and some nuclear batteries."
Samarium_Description = f"Samarium ({pt.Sm.symbol}) is a silvery rare earth metal. It is used in powerful magnets that work at high temperatures and in some cancer-treating medicines."
Europium_Description = f"Europium ({pt.Eu.symbol}) is a soft, silvery rare earth metal. It glows bright red and blue under certain light, and is used in TV screens, lamps, and to protect euro banknotes from forgery."
Gadolinium_Description = f"Gadolinium ({pt.Gd.symbol}) is a silvery rare earth metal that is magnetic near room temperature. It is used as a contrast agent in MRI scans."
Terbium_Description = f"Terbium ({pt.Tb.symbol}) is a soft, silvery rare earth metal. It gives off a green glow and is used in fluorescent lamps, screens, and some electronic devices."
Dysprosium_Description = f"Dysprosium ({pt.Dy.symbol}) is a silvery rare earth metal that helps magnets keep their strength at high temperatures. It is used in electric vehicle motors and wind turbines."
Holmium_Description = f"Holmium ({pt.Ho.symbol}) is a soft, silvery rare earth metal that has the strongest magnetic properties of any element. It is used in some lasers and in nuclear reactors."
Erbium_Description = f"Erbium ({pt.Er.symbol}) is a soft, silvery rare earth metal. It is used in fiber optic cables to boost signals for internet and phone data over long distances."
Thulium_Description = f"Thulium ({pt.Tm.symbol}) is the rarest of the naturally occurring rare earth elements. It is used in some medical lasers and in portable X-ray devices."
Ytterbium_Description = f"Ytterbium ({pt.Yb.symbol}) is a soft, silvery rare earth metal. It is used in very precise atomic clocks, lasers, and some stainless steel alloys."
Lutetium_Description = f"Lutetium ({pt.Lu.symbol}) is a dense, silvery rare earth metal and the hardest of its group. It is used in PET scan detectors and in some cancer treatments."
Hafnium_Description = f"Hafnium ({pt.Hf.symbol}) is a shiny, silvery metal that is very good at absorbing neutrons. It is used in nuclear reactor control rods and in computer chips."
Tantalum_Description = f"Tantalum ({pt.Ta.symbol}) is a hard, blue-gray metal that is extremely resistant to corrosion. It is used in tiny capacitors inside phones and computers, and in surgical implants."
Tungsten_Description = f"Tungsten ({pt.W.symbol}) is a dense, gray metal with the highest melting point of all metals. It is used in old light bulb filaments, drill bits, and heavy-duty tools."
Rhenium_Description = f"Rhenium ({pt.Re.symbol}) is a rare, silvery-white metal with a very high melting point. It is used in jet engine parts and as a catalyst in making gasoline."
Osmium_Description = f"Osmium ({pt.Os.symbol}) is a hard, bluish-white metal and the densest naturally occurring element. It is used in pen tips and electrical contacts that need to last a long time."
Iridium_Description = f"Iridium ({pt.Ir.symbol}) is a very hard, silvery metal and one of the most corrosion-resistant elements. It is used in spark plugs and is found in a layer of rock linked to the dinosaur extinction."
Platinum_Description = f"Platinum ({pt.Pt.symbol}) is a dense, silvery-white precious metal that does not tarnish. It is used in jewelry, catalytic converters, and some cancer-fighting medicines."
Gold_Description = f"Gold ({pt.Au.symbol}) is a soft, shiny, yellow metal that does not rust or tarnish. It has been treasured for jewelry and currency for thousands of years, and is used in electronics."
Mercury_Description = f"Mercury ({pt.Hg.symbol}) is a silvery metal that is liquid at room temperature. It is toxic and was once common in thermometers, but is now being phased out."
Thallium_Description = f"Thallium ({pt.Tl.symbol}) is a soft, bluish-gray metal that is highly toxic. It is used in some electronics and specialized optical lenses."
Lead_Description = f"Lead ({pt.Pb.symbol}) is a heavy, soft, bluish-gray metal that is toxic to humans. It is used in car batteries and radiation shielding, but has been removed from paint and gasoline."
Bismuth_Description = f"Bismuth ({pt.Bi.symbol}) is a brittle, silvery metal with a pink tint. It forms colorful, rainbow-like stair-step crystals and is used in medicines like stomach relievers."
Polonium_Description = f"Polonium ({pt.Po.symbol}) is a rare, highly radioactive metal discovered by Marie and Pierre Curie. It was named after Marie Curie's home country, Poland."
Astatine_Description = f"Astatine ({pt.At.symbol}) is the rarest naturally occurring element on Earth and is highly radioactive. Only tiny amounts exist at any time, and it is being researched for cancer treatment."
Radon_Description = f"Radon ({pt.Rn.symbol}) is a colorless, odorless, radioactive noble gas that seeps out of the ground. It can collect in basements and is a leading cause of lung cancer."
Francium_Description = f"Francium ({pt.Fr.symbol}) is an extremely rare and highly radioactive alkali metal. It is so unstable that only tiny amounts have ever been studied."
Radium_Description = f"Radium ({pt.Ra.symbol}) is a radioactive, silvery-white metal discovered by Marie and Pierre Curie. It once glowed in the dark paint on watch dials, but it was later found to be very dangerous."
Actinium_Description = f"Actinium ({pt.Ac.symbol}) is a soft, silvery, radioactive metal that glows faintly blue in the dark. It is being researched for use in targeted cancer therapies."
Thorium_Description = f"Thorium ({pt.Th.symbol}) is a weakly radioactive, silvery metal that is more common than uranium. It is being explored as a possible fuel for nuclear power plants."
Protactinium_Description = f"Protactinium ({pt.Pa.symbol}) is a rare, radioactive, silvery metal. It is found in tiny amounts in uranium ores and is mostly used in scientific research."
Uranium_Description = f"Uranium ({pt.U.symbol}) is a dense, radioactive, silvery metal. It is the main fuel used in nuclear power plants and nuclear weapons."
Neptunium_Description = f"Neptunium ({pt.Np.symbol}) is a radioactive, silvery metal and the first transuranic element ever made. It is named after the planet Neptune."
Plutonium_Description = f"Plutonium ({pt.Pu.symbol}) is a dense, radioactive metal that is mostly man-made. It is used in nuclear weapons and in power sources for spacecraft."
Americium_Description = f"Americium ({pt.Am.symbol}) is a radioactive, silvery metal made in nuclear reactors. A tiny amount of it is inside most household smoke detectors."
Curium_Description = f"Curium ({pt.Cm.symbol}) is a hard, radioactive, silvery metal made artificially. It was named after Marie and Pierre Curie and is used as a power source in space probes."
Berkelium_Description = f"Berkelium ({pt.Bk.symbol}) is a radioactive, man-made element named after Berkeley, California. It is produced only in tiny amounts and is mainly used to make heavier elements."
Californium_Description = f"Californium ({pt.Cf.symbol}) is a radioactive, man-made metal. It is a powerful neutron source used to start nuclear reactors and to find gold and oil."
Einsteinium_Description = f"Einsteinium ({pt.Es.symbol}) is a radioactive, man-made element first discovered in the debris of a hydrogen bomb test. It was named after Albert Einstein."
Fermium_Description = f"Fermium ({pt.Fm.symbol}) is a radioactive, man-made element named after physicist Enrico Fermi. It is only produced in very small amounts for research."
Mendelevium_Description = f"Mendelevium ({pt.Md.symbol}) is a radioactive, man-made element named after Dmitri Mendeleev, the creator of the periodic table. It is only ever made a few atoms at a time."
Nobelium_Description = f"Nobelium ({pt.No.symbol}) is a radioactive, man-made element named after Alfred Nobel, the founder of the Nobel Prizes. Only small amounts have ever been made."
Lawrencium_Description = f"Lawrencium ({pt.Lr.symbol}) is a radioactive, man-made element named after Ernest Lawrence, who invented the cyclotron. It is the last of the actinide series."
Rutherfordium_Description = f"Rutherfordium ({pt.Rf.symbol}) is a radioactive, man-made element named after physicist Ernest Rutherford. It only exists for a short time after being made in a lab."
Dubnium_Description = f"Dubnium ({pt.Db.symbol}) is a radioactive, man-made element named after Dubna, Russia, where it was studied. It breaks down within hours and has no practical use."
Seaborgium_Description = f"Seaborgium ({pt.Sg.symbol}) is a radioactive, man-made element named after chemist Glenn Seaborg. It was the first element named after a person who was still alive."
Bohrium_Description = f"Bohrium ({pt.Bh.symbol}) is a radioactive, man-made element named after physicist Niels Bohr. Only a few atoms have ever been made, and they last just seconds."
Hassium_Description = f"Hassium ({pt.Hs.symbol}) is a radioactive, man-made element named after the German state of Hesse. It is very unstable and is only made in tiny amounts for research."
Meitnerium_Description = f"Meitnerium ({pt.Mt.symbol}) is a radioactive, man-made element named after physicist Lise Meitner. It is extremely unstable and lasts only a fraction of a second."
Darmstadtium_Description = f"Darmstadtium ({pt.Ds.symbol}) is a radioactive, man-made element named after Darmstadt, Germany, where it was first made. Its atoms break apart in a fraction of a second."
Roentgenium_Description = f"Roentgenium ({pt.Rg.symbol}) is a radioactive, man-made element named after Wilhelm Röntgen, who discovered X-rays. It is only made a few atoms at a time."
Copernicium_Description = f"Copernicium ({pt.Cn.symbol}) is a radioactive, man-made element named after astronomer Nicolaus Copernicus. It is extremely short-lived and only made in particle accelerators."
Nihonium_Description = f"Nihonium ({pt.Nh.symbol}) is a radioactive, man-made element. It is named after Nihon, the Japanese name for Japan, and was the first element discovered in an Asian country."
Flerovium_Description = f"Flerovium ({pt.Fl.symbol}) is a radioactive, man-made element named after the Flerov Laboratory in Russia. Its atoms last only a few seconds at most."
Moscovium_Description = f"Moscovium ({pt.Mc.symbol}) is a radioactive, man-made element named after the Moscow region in Russia. Only a few atoms have ever been created, and they quickly decay."
Livermorium_Description = f"Livermorium ({pt.Lv.symbol}) is a radioactive, man-made element named after Lawrence Livermore National Laboratory in California. It decays in milliseconds."
Tennessine_Description = f"Tennessine ({pt.Ts.symbol}) is a radioactive, man-made element named after the state of Tennessee. It is the second heaviest element known, and very unstable."
Oganesson_Description = f"Oganesson ({pt.Og.symbol}) is a radioactive, man-made element and the heaviest known element. It was named after physicist Yuri Oganessian and exists for less than a millisecond."

Elements = [
    # Column 1
    Element("H", 0, 0,(0, 234, 255), Hydrogen_Description),
    Element("Li", 0, 1,(199, 255, 250),  Lithium_Description),
    Element("Na", 0, 2, (199, 255, 250), Sodium_Description),
    Element("K", 0, 3, (199, 255, 250), Potassium_Description),
    Element("Rb", 0, 4, (199, 255, 250), Rubidium_Description),
    Element("Cs", 0, 5, (199, 255, 250), Caesium_Description),
    Element("Fr", 0, 6, (199, 255, 250), Francium_Description),

    # Column 2
    Element("Be", 1, 1, (255, 199, 199), Beryllium_Description),
    Element("Mg", 1, 2, (255, 199, 199), Magnesium_Description),
    Element("Ca", 1, 3, (255, 199, 199), Calcium_Description),
    Element("Sr", 1, 4, (255, 199, 199), Strontium_Description),
    Element("Ba", 1, 5, (255, 199, 199), Barium_Description),
    Element("Ra", 1, 6, (255, 199, 199), Radium_Description),

    # Column 3
    Element("Sc", 2, 3, (252, 227, 255), Scandium_Description),
    Element("Y", 2, 4, (252, 227, 255), Yttrium_Description),
    Element("La", 2, 5, (162, 221, 222), Lanthanum_Description),
    Element("Ac", 2, 6, (255, 219, 156), Actinium_Description),

    # Column 4
    Element("Ti", 3, 3, (252, 227, 255), Titanium_Description),
    Element("Zr", 3, 4, (252, 227, 255), Zirconium_Description),
    Element("Hf", 3, 5, (252, 227, 255), Hafnium_Description),
    Element("Rf", 3, 6, (252, 227, 255), Rutherfordium_Description),

    # Column 4B
    Element("Ce", 3, 8, (162, 221, 222), Cerium_Description),
    Element("Th", 3, 9, (255, 219, 156), Thorium_Description),

    # Column 5
    Element("V", 4, 3, (252, 227, 255), Vanadium_Description),
    Element("Nb", 4, 4, (252, 227, 255), Niobium_Description),
    Element("Ta", 4, 5, (252, 227, 255), Tantalum_Description),
    Element("Db", 4, 6, (252, 227, 255), Dubnium_Description),

    # Column 5B
    Element("Pr", 4, 8, (162, 221, 222), Praseodymium_Description),
    Element("Pa", 4, 9, (255, 219, 156), Protactinium_Description),

    # Column 6
    Element("Cr", 5, 3, (252, 227, 255), Chromium_Description),
    Element("Mo", 5, 4, (252, 227, 255), Molybdenum_Description),
    Element("W", 5, 5, (252, 227, 255), Tungsten_Description),
    Element("Sg", 5, 6, (252, 227, 255), Seaborgium_Description),

    # Column 6B
    Element("Nd", 5, 8, (162, 221, 222), Neodymium_Description),
    Element("U", 5, 9, (255, 219, 156), Uranium_Description),

    # Column 7
    Element("Mn", 6, 3, (252, 227, 255), Manganese_Description),
    Element("Tc", 6, 5, (252, 227, 255), Technetium_Description),
    Element("Re", 6, 4, (252, 227, 255), Rhenium_Description),
    Element("Bh", 6, 6, (252, 227, 255), Bohrium_Description),

    # Column 7B
    Element("Pm", 6, 8, (162, 221, 222), Promethium_Description),
    Element("Np", 6, 9, (255, 219, 156), Neptunium_Description),

    # Column 8
    Element("Fe", 7, 3, (252, 227, 255), Iron_Description),
    Element("Ru", 7, 4, (252, 227, 255), Ruthenium_Description),
    Element("Os", 7, 5, (252, 227, 255), Osmium_Description),
    Element("Hs", 7, 6, (252, 227, 255), Hassium_Description),

    # Column 8B
    Element("Sm", 7, 8, (162, 221, 222), Samarium_Description),
    Element("Pu", 7, 9, (255, 219, 156), Plutonium_Description),

    # Column 9
    Element("Co", 8, 3, (252, 227, 255), Cobalt_Description),
    Element("Rh", 8, 4, (252, 227, 255), Rhodium_Description),
    Element("Ir", 8, 5, (252, 227, 255), Iridium_Description),
    Element("Mt", 8, 6, (225, 225, 225), Meitnerium_Description),

    # Column 9B
    Element("Eu", 8, 8, (162, 221, 222), Europium_Description),
    Element("Am", 8, 9, (255, 219, 156), Americium_Description),

    # Column 10
    Element("Ni", 9, 3, (252, 227, 255), Nickel_Description),
    Element("Pd", 9, 4, (252, 227, 255), Palladium_Description),
    Element("Pt", 9, 5, (252, 227, 255), Platinum_Description),
    Element("Ds", 9, 6, (225, 225, 225), Darmstadtium_Description),

    # Column 10B
    Element("Gd", 9, 8, (162, 221, 222), Gadolinium_Description),
    Element("Cm", 9, 9, (255, 219, 156), Curium_Description),

    # Column 11
    Element("Cu", 10, 3, (252, 227, 255), Copper_Description),
    Element("Ag", 10, 4, (252, 227, 255), Silver_Description),
    Element("Au", 10, 5, (252, 227, 255), Gold_Description),
    Element("Rg", 10, 6, (225, 225, 225), Roentgenium_Description),

    # Column 11B
    Element("Tb", 10, 8, (162, 221, 222), Terbium_Description),
    Element("Bk", 10, 9, (255, 219, 156), Berkelium_Description),

    # Column 12
    Element("Zn", 11, 3, (252, 227, 255), Zinc_Description),
    Element("Cd", 11, 4, (252, 227, 255), Cadmium_Description),
    Element("Hg", 11, 5, (252, 227, 255), Mercury_Description),
    Element("Cn", 11, 6, (225, 225, 225), Copernicium_Description),

    # Column 12B
    Element("Dy", 11, 8, (162, 221, 222), Dysprosium_Description),
    Element("Cf", 11, 9, (255, 219, 156), Californium_Description),

    # Column 13
    Element("B", 12, 1, (255, 241, 150), Boron_Description),
    Element("Al", 12, 2, (128, 255, 134), Aluminum_Description),
    Element("Ga", 12, 3, (128, 255, 134), Gallium_Description),
    Element("In", 12, 4, (128, 255, 134), Indium_Description),
    Element("Tl", 12, 5, (128, 255, 134), Thallium_Description),
    Element("Nh", 12, 6, (225, 225, 225), Nihonium_Description),

    # Column 13B
    Element("Ho", 12, 8, (162, 221, 222), Holmium_Description),
    Element("Es", 12, 9, (255, 219, 156), Einsteinium_Description),

    # Column 14
    Element("C", 13, 1, (0, 234, 255), Carbon_Description),
    Element("Si", 13, 2, (255, 241, 150), Silicon_Description),
    Element("Ge", 13, 3, (255, 241, 150), Germanium_Description),
    Element("Sn", 13, 4, (128, 255, 134), Tin_Description),
    Element("Pb", 13, 5, (128, 255, 134), Lead_Description),
    Element("Fl", 13, 6, (225, 225, 225), Flerovium_Description),

    # Column 14B
    Element("Er", 13, 8, (162, 221, 222), Erbium_Description),
    Element("Fm", 13, 9, (255, 219, 156), Fermium_Description),

    # Column 15
    Element("N", 14, 1, (0, 234, 255), Nitrogen_Description),
    Element("P", 14, 2, (0, 234, 255), Phosphorus_Description),
    Element("As", 14, 3, (255, 241, 150), Arsenic_Description),
    Element("Sb", 14, 4, (255, 241, 150), Antimony_Description),
    Element("Bi", 14, 5, (128, 255, 134), Bismuth_Description),
    Element("Mc", 14, 6, (225, 225, 225), Moscovium_Description),

    # Column 15B
    Element("Tm", 14, 8, (162, 221, 222), Thulium_Description),
    Element("Md", 14, 9, (255, 219, 156), Mendelevium_Description),

    # Column 16
    Element("O", 15, 1, (0, 234, 255), Oxygen_Description),
    Element("S", 15, 2, (0, 234, 255), Sulfur_Description),
    Element("Se", 15, 3, (0, 234, 255), Selenium_Description),
    Element("Te", 15, 4, (255, 241, 150), Tellurium_Description),
    Element("Po", 15, 5, (128, 255, 134), Polonium_Description),
    Element("Lv", 15, 6, (225, 225, 225), Livermorium_Description),

    # Column 16B
    Element("Yb", 15, 8, (162, 221, 222), Ytterbium_Description),
    Element("No", 15, 9, (255, 219, 156), Nobelium_Description),

    # Column 17
    Element("F", 16, 1, (0, 234, 255), Fluorine_Description),
    Element("Cl", 16, 2, (0, 234, 255), Chlorine_Description),
    Element("Br", 16, 3, (0, 234, 255), Bromine_Description),
    Element("I", 16, 4, (0, 234, 255), Iodine_Description),
    Element("At", 16, 5, (128, 255, 134), Astatine_Description),
    Element("Ts", 16, 6, (225, 225, 225), Tennessine_Description),

    # Column 17B
    Element("Lu", 16, 8, (162, 221, 222), Lutetium_Description),
    Element("Lr", 16, 9, (255, 219, 156), Lawrencium_Description),

    # Column 18
    Element("He", 17, 0, (255, 92, 92), Helium_Description),
    Element("Ne", 17, 1, (255, 92, 92), Neon_Description),
    Element("Ar", 17, 2, (255, 92, 92), Argon_Description),
    Element("Kr", 17, 3, (255, 92, 92), Krypton_Description),
    Element("Xe", 17, 4, (255, 92, 92), Xenon_Description),
    Element("Rn", 17, 5, (255, 92, 92), Radon_Description),
    Element("Og", 17, 6, (225, 225, 225), Oganesson_Description),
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

    for element in Elements:
        element.draw_description(window)

    for element in Elements:
        element.draw_bohr_model(window)
            
    pygame.display.update()
pygame.quit()