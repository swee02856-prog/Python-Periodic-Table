<div align="center">

<img width="805" height="446" alt="Screenshot_2026-12-13_11-42-53" src="https://github.com/user-attachments/assets/8c8f3eb2-122a-40fe-ab6a-d3f1fb523712" />

## Python Periodic Table

**A simple lightweight interactive periodic table built in Pygame**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-Game-41B4A5?style=for-the-badge)

</div>

# Features

- All 118 Elements, laid in the standard Periodic table arrangement
- Color coded elements accorded to their groups
- Icons become solid when your mouse is over them
- Click an element to learn more about its name, atomic mass, and facts
- Bohr model image for every element, (valence electrons are in orange)
- click the same element to close it or click on another

<img width="1196" height="492" alt="Screenshot_2026-12-13_11-24-21" src="https://github.com/user-attachments/assets/1a4afca8-166b-4e41-af8b-c463dd6f34f8" />


# Requirements

- Python 3.8 or newer
- Pygame
- _periodictable_ library

install them with:

```
pip install pygame periodictable
```

# How to run

- Clone this repository
- Make sure the assets folder is within the same folder as ```main.py```
- run it:
```
python main.py
```

# Building an executable 

Do this if you want to modify the file and build it without downloading from **_releases_**

Install PyInstaller and build with:

```
pip install pyinstaller
pyinstaller --onefile --windowed --add-data "assets:assets' --collect-data
periodictable --name PeriodicTable main.py
```

***IF YOU ARE ON WINDOWS***

use a semicolon in the argument ```assets;assets```. The finished program will appear in the dist folder. 

*Note for transition metals, orange electrons show the outermost shell, which will differ from valence electron count in other types of periodic table media*

# Credits

Made by swee02856-prog on github. "Seawee" on Slack.

Element data comes from the periodictable python library
