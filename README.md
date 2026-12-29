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

Install the requirements and PyInstaller:

```
pip install pygame periodictable pyinstaller
```

Then build from the repository root.

**Windows**
```
build.bat
```

**Linux / macOS**
```
bash build.sh
```

Or run PyInstaller directly:

```
# Windows
pyinstaller --noconfirm --clean --onefile --windowed --add-data "assets;assets" --collect-all periodictable --name PeriodicTable main.py

# Linux / macOS
pyinstaller --noconfirm --clean --onefile --windowed --add-data "assets:assets" --collect-all periodictable --name PeriodicTable main.py
```

The finished program appears in the `dist` folder (`PeriodicTable.exe` on Windows, `PeriodicTable` on Linux / macOS). `--collect-all periodictable` bundles the library and its data files inside the executable, and `main.py` loads `assets` through PyInstaller's extraction directory, so the executable works when run from any folder.

*Note for transition metals, orange electrons show the outermost shell, which will differ from valence electron count in other types of periodic table media*

# Credits

Made by swee02856-prog on github. "Seawee" on Slack.

Element data comes from the periodictable python library
