#include "sim_hal.hpp"
#include "pid.hpp"
#include <iostream>
#include <exception>

int main()
{
    try {
        SimHAL hal("127.0.0.1", 5000);

        PID shoulder_pid(1.0, 0.5, 0.0, -2.0, 2.0);
        PID elbow_pid(0.3, 0.1, 0.0, -2.0, 2.0);

        const double dt = 1.0/60.0;
        const double shoulder_target = 0.5;
        const double elbow_target = -0.3;

        JointState state = hal.readState();

        // Loop for 5s
        for (int i = 0; i < 300; i++){
            double shoulder_torque = shoulder_pid.compute(shoulder_target, state.position[0], state.velocity[0], dt);
            double elbow_torque = elbow_pid.compute(elbow_target, state.position[1], state.velocity[1], dt);
            hal.applyEffort({shoulder_torque, elbow_torque});
            state = hal.readState();

            // printing
            std::cout << "Time: " << (i + 1) * dt << " | Target: " << shoulder_target << " | Shoulder position: " 
                      << state.position[0] << " | Shoulder velocity: " << state.velocity[0] << " | Shoulder torque: "
                      << shoulder_torque << "\n";
            
            std::cout << " | Target: " << elbow_target << " | Elbow position: " 
                      << state.position[1] << " | Elbow velocity: " << state.velocity[1] << " | Elbow torque: "
                      << elbow_torque << "\n\n";


        }
        hal.applyEffort({0.0 , 0.0});

    } catch (const std::exception& e) {
        std::cerr << e.what() << "\n";
        return 1;
    }

    return 0;
}