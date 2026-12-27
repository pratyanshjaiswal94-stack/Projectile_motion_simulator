# Projectile Motion Simulator

## 1. Introduction

The Projectile Motion Simulator is a Python-based application that simulates the motion of an object launched at an angle to the horizontal.

It calculates important physical quantities and displays the projectile's trajectory using graphs and animation.

## 2. Features

- Calculates horizontal and vertical velocity components.
- Calculates maximum height, horizontal range and flight time.
- Displays the projectile trajectory.
- Simulates motion with and without air resistance.
- Compares both trajectories.
- Provides an animated visualization.
- Allows users to save trajectory graphs.

## 3. Technologies Used

- Python 3
- Tkinter for the graphical user interface.
- Matplotlib for plotting and animation.
- Math library for mathematical calculations.

## 4. Physics and Mathematical Model

For projectile motion without air resistance:

- Horizontal velocity: ux = u cos(theta)
- Vertical velocity: uy = u sin(theta)
- Maximum height: H = uy² / 2g
- Flight time: T = 2uy / g
- Horizontal range: R = ux × T

For air resistance, the simulator uses a quadratic drag model and Euler's numerical method to calculate the motion.

## 5. How to Run

Install the required libraries if necessary:

    sudo apt install python3-matplotlib python3-tk

Run the application:

    python3 simulator_gui.py

Enter the initial velocity, launch angle and gravitational acceleration, then click Simulate.

## 6. Conclusion

This project demonstrates the application of Python programming and numerical methods to a real-world physics problem. It also illustrates how air resistance affects projectile motion through graphical comparison and animation.
