#include <iostream>
#include "joint.hpp"
#include "joint_logger.hpp"

void resetJoint(Joint &joint) {
    // Reset the target to 0
    joint.setTarget(0.0);
}

void printJoint(const Joint &joint) {
    //Print position, velocity and target
    std::cout << "Position: "<< joint.getPosition() << '\n';
    std::cout << "Target: "<< joint.getTarget() << '\n';
    std::cout << "Velocity: "<< joint.getVelocity() << '\n';
}

int main() {
    Joint elbow(0.5);
    Joint shoulder(0.0);

    // shoulder target to 1.6
    shoulder.setTarget(1.6);

    // Set elbow target to 0.9
    elbow.setTarget(0.9);

    //testing
    printJoint(shoulder);
    printJoint(elbow);

    // reset shoulder
    resetJoint(shoulder);

    printJoint(shoulder);

    // log the current values
    {
    JointLogger logger("joint_log.csv");

    logger.log(shoulder);
    logger.log(elbow);
    }

    return 0;
}