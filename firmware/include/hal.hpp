#pragma once
#include <array>

struct JointState {
    std::array<double, 2> position{};
    std::array<double, 2> velocity{};
};

class HAL {
public:
    virtual ~HAL() = default;

    virtual JointState readState() = 0;

    virtual void applyEffort(const std::array<double, 2> &effort) = 0;
};