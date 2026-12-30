#include <iostream>
#include <cassert>
#include <cmath>
#include "pid.hpp"


int main() {
    PID controller(2.0, 0.5, 0.0);


    // Positive error
    assert(std::abs(controller.compute(1.0, 0.0, 0.0, 0.01) - 2.0) < 1e-9);

    // Negative error
    assert(std::abs(controller.compute(0.0, 1.0, 0.0, 0.01) + 2.0) < 1e-9);

    //Zero error
    assert(std::abs(controller.compute(1.0, 1.0, 0.0, 0.01) - 0.0) < 1e-9);

    // Different proportional gain
    PID controller2(3.6, 0.8, 0.0, -5.0, 5.0);
    assert(std::abs(controller2.compute(1.0, 0.0, 0.0, 0.01) - 3.6) < 1e-9);

    // Isolating integral
    PID integral_controller(0.0, 0.0, 2.0);
    assert(std::abs(integral_controller.compute(1.0, 0.0, 0.0, 0.01) - 0.02) < 1e-9);
    assert(std::abs(integral_controller.compute(1.0, 0.0, 0.0, 0.01) - 0.04) < 1e-9);
    assert(std::abs(integral_controller.compute(1.0, 0.0, 0.0, 0.01) - 0.06) < 1e-9);


    // Saturation 
    PID saturation_controller(2.0, 0.0, 0.0, -3.0, 3.0);

    //upper
    assert(std::abs(saturation_controller.compute(5.0, 0.0, 0.0, 0.01) - 3.0) < 1e-9);
    //lower
    assert(std::abs(saturation_controller.compute(-5.0, 0.0, 0.0, 0.01) + 3.0) < 1e-9);
    //unsaturated
    assert(std::abs(saturation_controller.compute(1.0, 0.0, 0.0, 0.01) - 2.0) < 1e-9);
    //exact
    assert(std::abs(saturation_controller.compute(1.5, 0.0, 0.0, 0.01) - 3.0) < 1e-9);

    // Wind up
    PID windup_controller(2.0, 0.0, 0.8, -3.0, 3.0);

    // blocked joint for 10 seconds
    for (int i = 0; i < 1000; i++) {
        assert(std::abs(windup_controller.compute(2.0, 0.0, 0.0, 0.01) - 3.0) < 1e-9);
    }
    //joint suddenly reaching its target
    assert(std::abs(windup_controller.compute(2.0, 2.0, 0.0, 0.01)) < 1e-9);

    // resetting

    PID reset_controller(0.0, 0.0, 2.0);

    for (int i = 0; i < 100; i++) {
        reset_controller.compute(1.0, 0.0, 0.0, 0.01);
    }

    assert(std::abs(reset_controller.compute(1.0, 1.0, 0.0, 0.01) - 2.0) < 1e-9);
    reset_controller.reset();
    assert(std::abs(reset_controller.compute(1.0, 1.0, 0.0, 0.01)) < 1e-9);

    //done-zo
    std::cout << "PID tests passed!" << std::endl;

    return 0;
};