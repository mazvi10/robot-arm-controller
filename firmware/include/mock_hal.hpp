#pragma once
#include <array>
#include "hal.hpp"

class MockHAL: public HAL{
    private:
        JointState state;
        double inertia = 0.2; //[kgm^2]
        double dt = 0.01; // [s]
        double damping = 0.1; //[Nms/rad]
    
    public:
        JointState readState() override;

        void applyEffort(const std::array<double, 2> &effort) override;

};