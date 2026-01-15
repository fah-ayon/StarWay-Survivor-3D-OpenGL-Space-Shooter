# StarWay Survivor: 3D OpenGL Space Shooter

StarWay Survivor is a 3D arcade-style space shooter developed using Python and OpenGL. The game features a spaceship navigating through an infinite, procedurally generated tunnel environment. Players must manage resources, avoid obstacles, and engage in high-stakes combat across five progressively difficult levels, culminating in unique boss encounters.

<div align="center">

## Gameplay Demonstration

[![StarWay Survivor Gameplay](https://i.ibb.co.com/wFLRwhsL/level1.jpg)](https://www.youtube.com/watch?v=y_s3ZcfHI7Q)

</div>

## Project Overview

The objective of StarWay Survivor is to survive an escalating series of challenges while maintaining health and fuel levels. The game utilizes a third-person perspective with dynamic camera effects such as screen shake to enhance the intensity of the action.

### Core Mechanics
* **Infinite Tunnel Generation:** A continuous environment that adapts its visual theme based on the current level.
* **Resource Management:** Players must balance Health Points (HP) and Fuel. Fuel is consumed during movement and depleted rapidly when the energy shield is active.
* **Combat System:** Dual-wing projectile firing to eliminate asteroids and enemy monsters.
* **Shield Mechanic:** A toggleable protective barrier that prevents collision damage at the cost of high fuel consumption.

---

## Game Controls

| Action | Key / Input |
| :--- | :--- |
| **Move Left / Right** | Left / Right Arrow Keys |
| **Move Up / Down** | Up / Down Arrow Keys |
| **Adjust Speed (Forward/Back)** | W / S Keys |
| **Fire Projectiles** | Spacebar |
| **Activate Shield** | X (Hold) |
| **Start Game** | Spacebar (at Start Screen) |
| **Restart Game** | R Key (after Game Over) |

---

## Level Progression

The game consists of five distinct zones, each featuring a unique visual theme and increased difficulty parameters.

1.  **Level 1: The Nebula** (Purple) - Introductory level with standard speeds and basic obstacles.
2.  **Level 2: The Magma Core** (Red) - Increased enemy density and movement speeds.
3.  **Level 3: The Toxic Waste** (Green) - Higher damage penalties for collisions.
4.  **Level 4: The Void** (Gray/Blue) - High-velocity environment requiring precise maneuvering.
5.  **Level 5: The Golden Sanctum** (Gold) - Final stage featuring the most complex enemy patterns and the ultimate boss.

---

## Boss Encounters

At the end of each level, players face a unique boss entity. Defeating a boss restores HP and fuel while advancing the player to the next stage.

* **The Nebula Spinner:** A core surrounded by spinning orbital rings.
* **Magma Cube Cluster:** A dense, multi-segmented geometric entity.
* **Toxic Spiker:** A highly aggressive urchin-like entity.
* **Void Twins:** Two connected ring-shaped entities with synchronized movement.
* **The Golden Sanctum Boss:** A massive golden sphere utilizing complex projectile patterns.

---

## Technical Specifications

### Graphics and Rendering
* **Engine:** PyOpenGL (OpenGL 3.0+ context).
* **Visual Effects:** Procedural particle systems for explosions and dual-wing thrusters.
* **HUD:** Real-time on-screen display for score, health, fuel, and boss vitality.
* **Collision Detection:** Axis-aligned and distance-based collision logic for projectiles and environmental hazards.

### Dependencies
To run this project, the following dependencies must be installed:
* Python 3.x
* PyOpenGL
* PyOpenGL_accelerate (optional, for performance)
* FreeGLUT

---

## Installation and Execution

1.  **Clone the Repository**
    ```bash
    git clone [https://github.com/yourusername/StarWay-Survivor.git](https://github.com/yourusername/StarWay-Survivor.git)
    cd StarWay-Survivor
    ```

2.  **Install Requirements**
    ```bash
    pip install PyOpenGL PyOpenGL_accelerate
    ```

3.  **Run the Game**
    ```bash
    python Project.py
    ```

---

## Contact

**Abdullah Al Fahad**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=flat&logo=linkedin)](https://www.linkedin.com/in/abdullahalfahadayon/)
[![Email](https://img.shields.io/badge/Email-Contact-red?style=flat&logo=gmail)](mailto:abdullah.al.fahad2@g.bracu.ac.bd)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black?style=flat&logo=github)](https://github.com/fah-ayon)

---