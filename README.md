# ARK Master Zoologist Tracker (AMZT)

![Version](https://img.shields.io/badge/version-0.9.0-blue)
![Python](https://img.shields.io/badge/Python-3-yellow)
![Interface](https://img.shields.io/badge/interface-CLI-green)

> "Welcome, survivor! My name is Terry, and I'm your AMZT assistant Dodo!" 🦤

AMZT is a Python command-line application designed to help ARK players work towards the **Master Zoologist achievement**. It combines basic creature information, personal taming progress and randomized taming challenges in one lightweight application.

This project was developed as a personal Python portfolio project, combining software development with an interest in prehistoric creatures and ARK.

**Current version: v0.9.0 | CLI Edition**

## Features

| Feature | Description |
| --- | --- |
| Progress | View the number of tamed creatures, completion percentage and remaining creatures. |
| Search Creature | Look up a creature by name and view its diet, taming method, preferred food, special-method information where available and taming status. |
| Database Viewer | Browse an overview of all 91 creatures and check their names, spelling, diets and taming statuses. |
| Random Creature Challenge (RCC) | Receive a randomly selected untamed creature as a challenge. Accept, reroll or decline the challenge, and record a successful tame. |
| Mark as Tamed | Register a successful tame through Creature Search or the RCC. Duplicate registrations are prevented. |
| Persistent Storage | Save taming progress locally in a CSV file so it remains available after restarting the application. |

All features share the same creature database. Recording a successful tame updates the information available to Progress, Creature Search, Database Viewer and the RCC.

## Getting started

### Requirements

- Python 3 (developed and tested by the author on Windows using Python 3.13).
- A terminal, such as Windows Terminal or PowerShell.
- A writable project directory for saving progress.

AMZT uses the Python standard library. No external Python packages, SQL database or `pip install` step are required.

### Running the application

1. Download this repository using **Code → Download ZIP**, or clone it using Git.
2. Extract the ZIP if necessary and keep all project files together in the same directory.
3. Open a terminal in that directory.
4. Run:

```bash
python ARK_Main.py
```

On Windows, if `python` is not available but the Python launcher is installed, use:

```powershell
py ARK_Main.py
```

## Main menu

```text
#####################
#        ARK        #
#       MASTER      #
#     ZOOLOGIST     #
#      TRACKER      #
#####################

[1] Progress
[2] Search Creature
[3] Database
[4] Random Creature Challenge
[0] Exit
```

### Example workflow

1. Select **Search Creature** and enter `Carcharodontosaurus`.
2. Review the creature's information.
3. After successfully taming it in ARK, select **Mark as Tamed**.
4. Return to the main menu and open **Progress**.
5. Your updated progress will be displayed. The creature will no longer be eligible for a Random Creature Challenge.

With one creature registered in a fresh database, the progress display will show:

```text
Right now, your progress is 1/91.
That means you are 1.1% done!
You still need to tame 90 creatures.
```

## Project structure

```text
ARK_Master_Zoologist_APP/
├── ARK_Main.py          # Application entry point and menu routing
├── ARK_MainMenu.py      # Main menu and user introduction
├── ARK_Extractor.py     # Creature search and screen-clearing utility
├── ARK_Progress.py      # Achievement progress calculations
├── ARK_Data.py          # Creature database viewer
├── ARK_RCC.py           # Random Creature Challenge
├── ARK_Updater.py       # Taming status updates and persistent storage
├── ARK_Database.csv     # Creature information and local taming status
├── ARK_TEST.py          # Manual development and testing playground
└── README.md
```

## Data storage

The application stores 91 creature records in a semicolon-delimited CSV file, `ARK_Database.csv`.

Each record contains seven fields:

- ID
- Creature name
- Diet
- Taming method
- Preferred food
- Special method
- Taming status (`Tamed` or `Not Tamed`)

The updater identifies a creature by its ID, modifies its status in memory and writes the updated records to a temporary file before replacing the original CSV. This avoids opening the original file in write mode before the new data has been written.

**Important:** this CSV also contains your personal progress. Keep a backup before replacing or updating the project files. Close the CSV in spreadsheet applications before registering a tame, as an open file may prevent the update on Windows.

## Technical skills demonstrated

- Modular Python programming and function reuse
- Control flow, loops and conditionals
- File handling and CSV reading/writing
- Data filtering, indexing and progress calculations
- Input normalization and basic validation
- Random selection from filtered data
- Persistent local data storage using `pathlib`
- Debugging, manual functional testing and GitHub version control

## Development roadmap

- **v0.9.0 — CLI Edition:** core terminal-based functionality, including creature search, progress tracking, database viewing, random challenges and persistent taming registration.
- **Future development:** refactor reusable application logic and develop a graphical desktop interface using Tkinter.
- **v1.0.0 — Planned GUI Edition:** the intended first graphical release of AMZT.

## Current limitations

- Taming progress is entered manually; AMZT does not connect to ARK or detect in-game achievements automatically.
- The current edition is a terminal application, not a graphical desktop application.
- Accepted challenges are not saved as active challenges after leaving the challenge screen or closing the application.
- Creature information is intended as a basic reference and is not a comprehensive or guaranteed up-to-date taming guide.

## Disclaimer

AMZT is an unofficial, fan-made application and is not affiliated with or endorsed by Studio Wildcard.

This application is designed to assist with tracking the Master Zoologist achievement, not to replace a comprehensive ARK encyclopedia. For detailed creature information, taming guides and game mechanics, please visit the [Official ARK Community Wiki](https://ark.wiki.gg/).

ARK and its associated intellectual property belong to their respective owners.

---

*Developed by Thom as a personal Python portfolio project.*

> "Happy taming, survivor!" — Terry the Dodo 🦤

**K.I.S.S. | Keep It Simple, Survivor.**

## Copyright & Ownership

Copyright © 2026 Thom Rosbag.

All rights reserved.

The ARK Master Zoologist Tracker (AMZT) is a personal software development project created and maintained by Thom Rosbag.

No permission is granted to redistribute, commercially exploit or claim authorship of the original project code without prior written permission, except as permitted by applicable law or GitHub's Terms of Service.

ARK and its associated intellectual property belong to their respective rights holders.
