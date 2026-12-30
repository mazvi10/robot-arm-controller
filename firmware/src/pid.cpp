#include "pid.hpp"
#include <algorithm>
#include <stdexcept>
#include <cmath>

PID::PID(double pro_gain, double der_gain, double int_gain, 
    double min_effort, double max_effort)
    : kp(pro_gain),
    kd(der_gain),
    ki(int_gain),
    min_effort(min_effort),
    max_effort(max_effort)
    {
        // Validate controller gains
        if (!std::isfinite(kp) || !std::isfinite(kd) || !std::isfinite(ki) || kp < 0 || kd < 0 || ki < 0) {
            throw std::invalid_argument("Invalid PID gains");
        }

        // Validate torque limits
        if (!std::isfinite(min_effort) ||!std::isfinite(max_effort) ||min_effort > max_effort) {
            throw std::invalid_argument("Invalid effort limits");
        }
    }

double PID::compute(double target, double position, double velocity, double dt) {

    // Validation
    if (!std::isfinite(dt) || dt <= 0.0) {
    throw std::invalid_argument("Timestep must be positive");
    }

    if (!std::isfinite(target) ||!std::isfinite(position) || !std::isfinite(velocity)) {
        throw std::invalid_argument("Invalid controller input");
    }

    //error
    double error = target - position;
    double possible_integral = integral + dt*error;
    double possible_torque = kp*error + ki*possible_integral - kd*velocity;

    // conditions 
    bool upper_windup = (possible_torque > max_effort) && (error > 0);
    bool lower_windup = (possible_torque < min_effort) && (error < 0);

    if (!upper_windup && !lower_windup) {
        integral = possible_integral;
    }

    double torque = kp*error + ki*integral - kd*velocity;

    // Validating torque
    if (!std::isfinite(torque)) {
        throw std::overflow_error("PID torque overflow");
    }

    return (std::clamp(torque, min_effort, max_effort));
}

void PID::reset(){
    integral = 0.0;
}