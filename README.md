# 🎵 KALYANI Music Player

A Python-based music player with synchronized lyrics, typewriter animation, and playback controls.

The player reads `.lrc` lyric files and displays lyrics according to the song timeline like a karaoke system.

---

# ✨ Features

## 🎶 Music Player

- Play MP3 songs
- Pause playback
- Resume playback
- Stop song
- Volume control


## 🎤 Lyrics System

- Supports `.lrc` lyric files
- Automatic lyric synchronization
- Displays lyrics according to song time
- Typewriter animation effect
- Dynamic typing speed based on next lyric timing


## ⌨️ Typing Animation

Lyrics appear like:

```
🎤 She has those kohl-lined eyes
```

Characters are printed one by one.

Typing speed automatically changes:

- Short gap between lyrics → Faster typing
- Long gap between lyrics → Slower typing


---

# 📁 Project Structure

```
KALYANI_PLAYER/

│
├── app.py
│
├── song.mp3
│
├── lyrics.lrc
│
└── README.md

```


---

# ⚙️ Requirements

Python version:

```
Python 3.10+
```


Install required package:

```bash
pip install pygame
```


---

# ▶️ Run Project

Open terminal inside project folder:

```bash
python app.py
```


---

# 🎮 Controls

```
========================
     KALYANI PLAYER
========================

1  Play
2  Pause
3  Resume
4  Stop
5  Volume Up
6  Volume Down
7  Exit

```


---

# 🎤 Lyrics File Format

The player uses `.lrc` files.


Example:

```lrc
[00:20.00]She has those kohl-lined eyes
[00:23.00]Those eyes brimming with emotion
[00:30.00]When I saw your dimples
```


Format:

```
[minutes:seconds.milliseconds]Lyrics text
```


Example:

```
[01:15.50]Hello world
```

Means:

```
1 minute 15 seconds 500 milliseconds
```

---

# 🧠 How It Works


## 1. Load Song

Python loads the MP3 file using pygame mixer.


## 2. Read Lyrics

The program reads:

```
lyrics.lrc
```

and converts timestamps into seconds.


Example:

```
[00:20.00]
```

becomes:

```
20 seconds
```


## 3. Sync Lyrics

The program checks:

```
Current Song Time
        |
        |
        v
Lyric Timestamp
```

When the time matches, the lyric appears.


## 4. Type Animation

The lyric speed is calculated:

```
Next lyric time - Current lyric time
```

Example:

```
Line 1
00:20

Line 2
00:25
```

Available typing time:

```
5 seconds
```

---

# 🛠 Technologies Used

## Python

Main programming language


## Pygame

Used for:

- Audio playback
- Volume control


## Threading

Used for:

- Running lyrics separately
- Keeping music playing


## Regex

Used for:

- Reading `.lrc` timestamps


---

# 📸 Example Output

```
▶ Playing


🎤 She has those kohl-lined eyes

🎤 Those eyes brimming with emotion

🎤 When I saw your dimples

```

---

# 🚀 Future Improvements

## UI

- Tkinter GUI
- PyQt interface
- Dark mode


## Music Features

- Playlist system
- Next/Previous song
- Shuffle
- Repeat mode


## Lyrics Features

- Scrolling lyrics
- Highlight current word
- Karaoke mode


## Player Features

- Album cover
- Song search
- Music library
- Equalizer


---

# 📦 Installation Guide

Clone or download project:

```
KALYANI_PLAYER
```

Install dependencies:

```bash
pip install pygame
```


Add:

```
song.mp3
lyrics.lrc
```

Run:

```bash
python app.py
```


---

# 👨‍💻 Author

Python Music Player Project


---

# 📜 License

This project is for learning and personal development purposes.