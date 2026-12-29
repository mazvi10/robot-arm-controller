
#include <iostream>
#include <cassert>
#include <cmath>
#include "mock_hal.hpp"


int main() {
    MockHAL articulation;

    //Initial state
    JointState state = articulation.readState();

    assert(state.position[0] == 0.0);
    assert(state.position[1] == 0.0);
    assert(state.velocity[0] == 0.0);
    assert(state.velocity[1] == 0.0);

    // positive torque
    articulation.applyEffort({1.0, 0.0});
    state = articulation.readState();

    assert(std::abs(state.velocity[0] - 0.05) < 1e-9);
    assert(std::abs(state.position[0] - 0.0005) < 1e-9);
    assert(state.velocity[1] == 0.0);
    assert(state.position[1] == 0.0);

    // negative torque
    articulation.applyEffort({0.0, -1.0});
    state = articulation.readState();

    assert(std::abs(state.velocity[1] + 0.05) < 1e-9);
    assert(std::abs(state.position[1] + 0.0005) < 1e-9);

    // testing damping
    double prev_velocity = state.velocity[0];
    articulation.applyEffort({0.0, 0.0});
    state = articulation.readState();

    assert(std::abs(state.velocity[0]) < std::abs(prev_velocity));

    std::cout << "HAL tests passed!" << std::endl;

    return 0;
}