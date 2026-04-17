# KeyboardPref (Linux)

Every day I work with my English laptop (GB layout) and my external Spanish keyboard.
When switching to Linux and start working, I realise I have the wrong keyboard layout set. I had to open the terminal and run setxkbmap *** manually.
So I had the idea of creating a small Python script to solve this problem.

This script runs every time you log in to Linux. A small Tkinter window will pop up and ask which keyboard layout you want to use (GB or ES), and it applies it automatically.

---

## How It Works

- When starting Linux, a Tkinter popup window asks which layout you are using.
  
  <img width="268" height="130" alt="image" src="https://github.com/user-attachments/assets/c827d33a-8f75-4084-af23-2536091ea2d4" />

- After getting the input, keyboard layout is set using `setxkbmap`.
  
  <img width="271" height="124" alt="image" src="https://github.com/user-attachments/assets/49e17d97-b06f-4e99-b60a-229bbdeb78f7" />


## Features
  
- Runs on login through a `.desktop` autostart file
- Easy to extend (add more layouts in a few lines)
- Includes an installer (`install.sh`) for quick setup

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/venancio12099/keyboardPref.git
cd keyboardPref
