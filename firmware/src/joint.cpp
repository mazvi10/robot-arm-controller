#include "joint.hpp"

Joint::Joint(double init_pos)
    : position(init_pos),
      velocity(0.0),
      target(init_pos) {}

void Joint::setTarget(double new_target) {
    target = new_target;
}

double Joint::getPosition() const {
    return position;
}

double Joint::getVelocity() const {
    return velocity;
}

double Joint::getTarget() const {
    return target;
}