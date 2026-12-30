#include <iostream>
#include <array>
#include "pid.hpp"
#include "mock_hal.hpp"

int main() {
    MockHAL articulation;

    PID controller1(2.0, 0.5, 0.8);
    PID controller2(2.0, 0.5, 0.8);

    std::array<double, 2> target = {1.0, -0.5};
    std::array<double, 2> effort{};

    double dt = 0.01;

    for (int step = 0; step < 1000; step++) {

        JointState state = articulation.readState();

        // torques
        effort[0] = controller1.compute(target[0], state.position[0], state.velocity[0], dt);
        effort[1] = controller2.compute(target[1], state.position[1], state.velocity[1], dt);
        articulation.applyEffort(effort);

        // results
        if ((step % 100) == 0){
            state = articulation.readState();
            std::cout << "Time: " << (step + 1) * dt << " s\n";
            std::cout << "Joint 1: target = " << target[0] << ", position = " << state.position[0] << "\n";
            std::cout << "Joint 2: target = " << target[1] << ", position = " << state.position[1] << "\n\n";
        }   
    }

    return 0;
}