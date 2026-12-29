#include "mock_hal.hpp"

JointState MockHAL::readState() {
    return state;
}

void MockHAL::applyEffort(const std::array<double, 2>& effort) {
    for (int i = 0; i < 2; i++) {
        // acceleration
        double accel = (effort[i] - damping*state.velocity[i])/inertia ;

        // Update velocity
        state.velocity[i] = state.velocity[i] + accel*dt;

        //Update position
        state.position[i] = state.position[i] + state.velocity[i]*dt;
    }
}