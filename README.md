# robot-arm-controller
A 2-DOF robotic arm controller integrating embedded C++, NVIDIA Isaac Sim, Python, and custom PCB design


The basic idea is to create an  interdisciplinary robotics project exploring embedded systems, closed-loop control, PCB design, and physics-based simulation through a 2-degree-of-freedom robotic arm.

The project combines a C++ firmware-style controller with a Python-based NVIDIA Isaac Sim environment, alongside the design of a custom motor controller PCB in KiCad.

## Objectives

- Design a two-joint robotic arm in NVIDIA Isaac Sim using Python.

- Implement a hardware abstraction layer in C++.

- Develop PID-based joint control and trajectory generation.

- Establish bidirectional communication between the controller and simulation.

- Design a custom controller PCB using KiCad.

- Evaluate controller performance through simulated experiments.

## Technologies

C++
Python
NVIDIA Isaac Sim
KiCad
CMake
TCP/IP sockets

## System Architecture

### Block diagram

### Client Server Communication

I chose a client-server architecture to keep the C++ controller separate from the Isaac Sim environment. Python acts as the server since it manages the simulated robot, while the C++ firmware acts as the client, sending commands and receiving joint measurements.

Design choices:

TCP: Chosen over UDP to ensure the delivered messages are not cut and in order

Localhost: Both programs run on the same machine, so external network communication is unnecessary

Text-based messages: Easier to read, parse and debug

Newline delimiters and receive buffering: Used to identify complete messages since TCP does not preserve message boundaries

The communication layer is first tested using mock joint measurements to isolate networking issues before integrating Isaac Sim

## Testing

The Python server was tested independently of Isaac Sim using pytest. All seven tests passed, covering valid commands, invalid numerical inputs, missing arguments and unrecognized commands


