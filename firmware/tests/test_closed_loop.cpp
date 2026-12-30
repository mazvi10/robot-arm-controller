#include "sim_hal.hpp"
#include "pid.hpp"
#include <iostream>
#include <exception>
#include <fstream> // for csv
#include <iomanip>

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

        std::ofstream log("dual_joint_tracking.csv");

        if (!log.is_open()) {
            throw std::runtime_error("Failed to open log file");
        }

        log << std::setprecision(10);

        log << "time_s,"
            << "shoulder_target_rad,"
            << "shoulder_position_rad,"
            << "shoulder_velocity_rad_s,"
            << "shoulder_torque_Nm,"
            << "elbow_target_rad,"
            << "elbow_position_rad,"
            << "elbow_velocity_rad_s,"
            << "elbow_torque_Nm\n";

        // Loop for 5s
        for (int i = 0; i < 300; i++){
            double shoulder_torque = shoulder_pid.compute(shoulder_target, state.position[0], state.velocity[0], dt);
            double elbow_torque = elbow_pid.compute(elbow_target, state.position[1], state.velocity[1], dt);
            hal.applyEffort({shoulder_torque, elbow_torque});
            state = hal.readState();

            // printing
            log << (i + 1) * dt << ","
                << shoulder_target << ","
                << state.position[0] << ","
                << state.velocity[0] << ","
                << shoulder_torque << ","
                << elbow_target << ","
                << state.position[1] << ","
                << state.velocity[1] << ","
                << elbow_torque << "\n";


        }
        hal.applyEffort({0.0 , 0.0});
        log.close();

    } catch (const std::exception& e) {
        std::cerr << e.what() << "\n";
        return 1;
    }

    return 0;
}