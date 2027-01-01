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

### Hardware Abstraction Layer (HAL) and PID Controller

Before integrating the controller with Isaac Sim, I wanted to test the control algorithm independently. I implemented a HAL to separate the control logic from the underlying hardware and developed a MockHAL using simplified rotational dynamics. This allowed me to test each component of the PID controller without relying on an external simulation.

#### Design Choices

Mock plant: Independent joints with inertia and viscous damping, neglecting gravity and joint coupling

Timestep: 0.01 s (100 Hz), using semi-implicit Euler integration

Independent PID instances: Each joint maintains its own gains and error history

Saturation: Limits commanded torque to ±3 N·m by default

Anti-windup: Prevents further accumulation of error when it would worsen saturation

Reset and validation: Clears accumulated error and rejects invalid inputs

PID Components

P (Proportional): Calculates torque based on the current position error. When tested alone, it resulted in really big oscillations

D (Derivative): Uses measured angular velocity to introduce damping, reducing recorded overshoot from 77.78% to 16.93%

I (Integral): Accumulates error over time to address persistent disturbances and steady-state error

Weirdly enough, the PD controller performed better than the full PID controller in my mock system. Since the model neglects gravity and external disturbances, adding integral control introduced unnecessary overshoot (according to my research).

### Closed-Loop Control

#### Design Choices
- Used effort control instead of Isaac Sim's built-in position control to test my own PID implementation.
- Used TCP sockets to communicate joint measurements and effort commands between Python and C++.
- Kept the controller separate from the simulation through a hardware abstraction layer (HAL).
- Included output saturation and anti-windup to account for actuator limitations.
- Logged joint positions, velocities, target angles and applied efforts to evaluate tracking performance.

#### Concept Notes
- **Closed-loop control:** Uses measured joint positions to continuously correct tracking errors.
- **Effort control:** Applies torque to the joints rather than directly prescribing their positions.
- **Anti-windup:** Prevents excessive accumulation of the integral term when the controller output saturates.
- **Joint coupling:** Movement of one joint can affect the dynamics of another.
- **Timestep:** Determines how frequently the controller updates and affects the numerical calculation of integral and derivative terms.
- **PID tuning:** Balancing responsiveness, overshoot, oscillations and steady-state error.

### Hardware Schematic Design

#### Design Choices
- Selected the STM32G431 for its hardware timers, ADCs and floating-point capabilities.
- Used a DRV8833 dual H-bridge to independently control two brushed DC motors using a single IC.
- Selected external AS5600 magnetic angle sensors for absolute joint position feedback.
- Chose analog feedback to avoid the I²C address conflict between the two sensors.
- Added RC low-pass filters to reduce noise in joint angle measurements.
- Used 0.2 Ω current-sensing resistors for a nominal 1 A current regulation threshold per motor.
- Added hardware enable and fault signals to support software fault handling.
- Used a 3.3 V LDO regulator and a separate 5 V motor supply rail.
- Chose the internal MCU oscillator to reduce component count.
- Added SWD, UART and test points for programming, communication and debugging.

#### Concept Notes
- **Decoupling capacitors:** Store charge locally and supply additional current during sudden changes in demand, reducing voltage fluctuations.
- **Bulk capacitance:** Helps handle larger and longer-duration supply fluctuations caused by motors.
- **Grounding:** Components share a voltage reference, but physical return current paths matter during PCB layout.
- **H-bridge:** Uses four switches to reverse the direction of current through a motor.
- **PWM:** Controls the average applied motor voltage by varying the duty cycle.
- **Charge pump:** Generates a voltage above the motor supply to drive the high-side MOSFETs.
- **Shunt resistor:** Converts current into a measurable voltage through Ohm's law.
- **Pull-up/pull-down resistor:** Establishes a default logic state when a signal is not actively driven.
- **Open-drain output:** Can pull a signal low but requires a pull-up resistor to establish a high state.
- **ADC and VREF:** Convert analog voltages into digital measurements using a reference voltage.
- **RC low-pass filter:** Attenuates high-frequency noise. Selected 10 kΩ and 100 nF for a nominal cutoff frequency of 159 Hz.
- **LDO:** Reduces voltage by dissipating excess energy as heat.
- **SWD:** Allows firmware programming and hardware debugging.
- **UART:** Enables asynchronous serial communication with a host computer.
- **ERC:** Checks schematic connectivity and electrical rules but does not guarantee circuit functionality.

## Testing

### Software 

- The Python server was tested independently of Isaac Sim using pytest. All seven tests passed, covering valid commands, invalid numerical inputs, missing arguments and unrecognized commands
- Tested TCP communication between the C++ controller and Python simulation
- Tested PID behavior, output saturation, anti-windup and reset using a mock plant
- Verified independent movement and closed-loop position control of both joints in Isaac Sim
- Recorded joint positions, velocities and applied efforts to evaluate tracking performance

### Hardware 

- Completed the schematic with zero ERC errors
- Hardware design remains provisional; component sizing, footprint verification, PCB layout and physical validation are outstanding


