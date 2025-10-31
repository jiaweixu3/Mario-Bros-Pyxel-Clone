# 🧱 Mario Bros. (1983) – Pyxel Clone

A faithful, **from-scratch clone of the 1983 arcade classic** *Mario Bros.*, built in **Python** using the [Pyxel](https://github.com/kitao/pyxel) library.  

This project showcases a complete game built with **object-oriented programming**, a **custom physics engine**, and **advanced enemy AI**, all within a retro-style pixel environment.

---

## ✨ Core Features

* **Custom Physics Engine:** Realistic jump mechanics with momentum, acceleration, and gravity.  
* **Advanced Enemy AI:** Unique behaviors for each enemy type:  
  * **Turtle (Shellcreeper):** Patrols the ground.  
  * **Crab (Sidestepper):** Speeds up after the first hit.  
  * **Fly (Fighter Fly):** Hops, only flippable while grounded.  
* **Pixel-Perfect Collision Detection:** Handles all entity interactions (player-enemy, player-platform, enemy-platform).  
* **Dynamic Game Loop:** Manages enemy spawning, screen wrap-around, and stage progression.  
* **Faithful Mechanics:** Includes POW block, platform flipping, three lives, and a full game over system.  
* **Modular OOP Design:** Scalable structure, easy to add new enemies, blocks, or features.  

---

## 🕹️ How to Play

### 🔧 Requirements
* **Python ≥ 3.8**  
* **Pyxel:**  
```bash
pip install pyxel
```

### 🎮 Controls

| Key | Action |
| :--- | :--- |
| `←` / `→` | Move Mario |
| `↑` | Jump |
| `Q` / `ESC`| Quit Game |


### 📜 Gameplay Rules
* You start with **3 lives**.
* Hit platforms **from below** an enemy to flip it.
* **Kick** flipped enemies to defeat them.
* Touching an unflipped enemy costs one life.
* Clear all enemies to advance to the next stage.
* Lose all lives, and it's **Game Over**.

---

## 🛠️ Tech Stack

* **Language:** **Python**
* **Library:** **[Pyxel](https://github.com/kitao/pyxel)**
* **Core Concepts:** Object-Oriented Programming (OOP) · Custom 2D Physics · Game Loop Design · State Management · Collision Detection · Enemy AI

---

## 🧩 Repository Contents

* `**GAME.py**`: Main entry point. Initializes Pyxel and runs the game loop.
* `**Board.py**`: The central controller. Manages all game objects, state, collisions, and stage progression.
* `**Mario.py**`: The player class. Handles all player physics, movement, animation, and states.
* `**Enemy.py**`: The abstract base class (superclass) for all enemies.
* `**Enemies.py**`: Contains the specific enemy subclasses (`Turtle`, `Crab`, `Fly`), each with unique AI logic.
* `**Block.py**`: The base class for all static objects.
* `**Platform.py**`: Manages groups of blocks and their interactions (like being hit from below).
* `**Constants.py**`: Global constants (screen size, gravity, sprite coordinates).
* `**characters.pyxres**`: The Pyxel resource file containing all sprites and visuals.

---

## 👥 Authors

* **Tomy Liu**
* **Jiawei Xu**
