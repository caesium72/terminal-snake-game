# 🐍 Terminal Snake Game

A classic Snake game implementation using Python's curses library, designed to run entirely in your terminal!

![Python](https://img.shields.io/badge/python-v3.6+-blue.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 🎮 Features

- **Classic Snake Gameplay** - Control a growing snake and eat food
- **Smooth Controls** - Responsive arrow key and WASD controls
- **Score Tracking** - Real-time score display with high score memory
- **Progressive Difficulty** - Game speeds up as your score increases
- **Collision Detection** - Accurate wall and self-collision detection
- **Colorful Graphics** - Terminal-based color graphics using curses
- **Game Over Screen** - Shows final score with restart option
- **Cross-Platform** - Works on Windows, Linux, and macOS

## 🕹️ Controls

| Key | Action |
|-----|--------|
| `↑` `↓` `←` `→` or `W` `A` `S` `D` | Move snake |
| `Q` | Quit game |
| `R` | Restart game (anytime) |

## 🚀 Quick Start

### Prerequisites

- Python 3.6 or higher
- For Windows: `windows-curses` package

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/caesium/terminal-snake-game.git
   cd terminal-snake-game
   ```

2. **Install dependencies (Windows only):**
   ```bash
   pip install windows-curses
   ```

3. **Run the game:**
   ```bash
   python snake_game.py
   ```

## 🎯 How to Play

1. **Start the game** - Run `python snake_game.py`
2. **Control the snake** - Use arrow keys or WASD to move
3. **Eat food** - Navigate to the red `*` symbols to grow and score points
4. **Avoid collisions** - Don't hit walls or your own body
5. **Beat your high score** - Game gets faster as you score more points!

## 🖥️ System Requirements

- **Terminal Size:** Minimum 40×10 characters (larger recommended for better experience)
- **Python Version:** 3.6+
- **Dependencies:**
  - `curses` (built-in on Unix systems)
  - `windows-curses` (for Windows users)

## 🎨 Game Elements

| Symbol | Description |
|--------|-------------|
| `@` | Snake head (green) |
| `#` | Snake body (green) |
| `*` | Food (red) |
| `#` | Border walls |

## 📊 Scoring System

- **+10 points** for each food item eaten
- **High score** is automatically saved during your session
- **Speed increase** every 50 points for added challenge

## 🛠️ Technical Details

### Architecture
- **Object-Oriented Design** - Clean, modular Python classes
- **Curses Library** - Cross-platform terminal graphics
- **Game Loop Pattern** - Smooth 60+ FPS gameplay
- **Collision Detection** - Efficient boundary and self-collision checking

### File Structure
```
terminal-snake-game/
├── snake_game.py      # Main game file
├── README.md          # This file
└── LICENSE           # MIT License
```

## 🐛 Troubleshooting

### Common Issues

**"No module named '_curses'" (Windows)**
```bash
pip install windows-curses
```

**"Terminal too small" error**
- Resize your terminal window to at least 40×10 characters
- Or maximize your terminal window

**Game running too fast/slow**
- The game automatically adjusts speed based on your score
- On slower systems, performance may vary

## 🤝 Contributing

Contributions are welcome! Here are some ways you can help:

- 🐛 Report bugs
- 💡 Suggest new features
- 🔧 Submit pull requests
- 📖 Improve documentation

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with Python's built-in `curses` library
- Inspired by the classic Nokia Snake game
- Thanks to the `windows-curses` project for Windows compatibility

## 📧 Contact

**Author:** caesium  
**Email:** eka.caesium721@gmail.com  
**GitHub:** [@caesium](https://github.com/caesium)

---

**Enjoy the game! 🐍🎮**

*Star ⭐ this repository if you found it helpful!*
