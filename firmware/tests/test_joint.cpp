#include <iostream>
#include "joint.hpp"

int main() {
    Joint shoulder(0.8);
    Joint elbow(0.5);

    // Testing if intialization worked
    if (shoulder.getPosition() != 0.8) {
        std::cerr << "Position initialization failed\n";
        return 1;
    }

    if (shoulder.getVelocity() != 0.0) {
        std::cerr << "Velocity initialization failed\n";
        return 1;
    }

    if (shoulder.getTarget() != 0.8) {
        std::cerr << "Target initialization failed\n";
        return 1;
    }

    // Testing setting target
    shoulder.setTarget(1.3);

    if (shoulder.getTarget() != 1.3) {
        std::cerr << "Target update failed\n";
        return 1;
    }

    // Testing shoulder's position stays the same
    if (shoulder.getPosition() != 0.8) {
        std::cerr << "POsition was modified\n";
        return 1;
    }


    // Testing elbow's position stays the same
    if (elbow.getPosition() != 0.5) {
        std::cerr << "POsition was modified\n";
        return 1;
    }

    std::cout << "All joint tests passed\n";

    return 0;
}