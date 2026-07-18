# 🎵 Terminal-Based Lyric Synchronizer

A real-time command-line audio player that perfectly synchronizes `.mp3` audio tracks with `.lrc` lyric files. Built entirely in Python, this script bypasses standard console output limitations to deliver a humanized typing animation and vibrant terminal aesthetics.


## 🚀 Tech Stack-
* **Language:** Python 3.14
* **Audio Engine:** Pygame (`pygame.mixer`)
* **Standard Libraries:** `time`, `random`
* Song Used - Janice STFU by Drake 


## 🧠 Core Engineering Concepts-
* **Audio-Time Synchronization:** Calculates delta time (target timestamp vs elapsed time) to lock lyric rendering precisely to the audio track's timeline.
* **System-Level Buffer Flushing:** Utilizes `flush=True` to bypass operating system output buffering, enabling a buttery-smooth, character-by-character render.
* **Humanized Animation Delay:** Implements pseudo-random time intervals (`random.uniform`) to simulate a natural, non-robotic typing effect.
* **ANSI Terminal Styling:** Leverages octal escape sequences (e.g., `\033[96m`) to inject vibrant colors directly into the standard output stream without external UI libraries.
* **Dynamic String Manipulation:** Parses standard `[mm:ss.xx]` LRC metadata seamlessly using Python string slicing.


## 🛠️ Usage-
1. Clone the repository to your local machine.
2. Ensure you have `pygame` installed (`pip install pygame`).
3. Download audio file (`janice.mp3`) and lyric file (`janice.lrc`) & put them in the root directory.
4. Run the player & **Enjoy :)** :
   ```bash
   python player.py
