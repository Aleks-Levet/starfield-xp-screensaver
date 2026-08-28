# XP Starfield

A Python/Pygame recreation of the classic Windows XP starfield screensaver. This project features true 3D perspective projection, motion blur, and interactive mouse controls, including an autopilot mode that smoothly glides between randomized speeds.

## Prerequisites

You will need Python 3 installed on your computer, along with the `pygame` library. 

You can install the required library using pip:
```bash
pip install pygame
```

## How to Run:

* Clone or download this repository.

* Open a terminal or command prompt in the project folder.

* Run the script:
```
python starfield.py
```

##Controls

### The simulation is controlable using your mouse:

* Mouse Wheel Up/Down: Manually increase or decrease the **flight speed**. (Note: Using this will disable *Autopilot* if it is currently running).

* Left Click: Toggle the **Motion Blur** effect on and off.

* Middle Click (Scroll Wheel Click): Toggle **Fullscreen mode.**

* Right Click: **Toggle Autopilot.** When enabled, the simulation will automatically and smoothly transition between random speeds (using a logarithmic distribution for a natural feel) every 10 seconds.
