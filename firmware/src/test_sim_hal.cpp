#include "sim_hal.hpp"
#include <iostream>
#include <exception>

int main()
{
    try {
        SimHAL hal("127.0.0.1", 5000);

        JointState state = hal.readState();

        std::cout << "Initial positions: "
                  << state.position[0] << ", "
                  << state.position[1] << "\n";

        // Apply constant torque for 0.2 seconds
        for (int i = 0; i < 12; i++) {

            hal.applyEffort({0.1, 0.0});

            state = hal.readState();

            std::cout
                << "Step: " << i + 1
                << " | Shoulder: " << state.position[0]
                << " | Elbow: " << state.position[1]
                << " | Shoulder velocity: " << state.velocity[0]
                << " | Elbow velocity: " << state.velocity[1]
                << "\n";
        }

    } catch (const std::exception& e) {

        std::cerr << e.what() << "\n";
        return 1;
    }

    return 0;
}