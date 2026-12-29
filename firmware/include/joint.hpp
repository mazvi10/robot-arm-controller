#pragma once

class Joint {
private:
    double position;
    double velocity;
    double target;

public:
    explicit Joint(double init_pos);

    void setTarget(double new_target);

    double getPosition() const;
    double getVelocity() const;
    double getTarget() const;
    void updateState(double new_position, double new_velocity);
};