#include "joint_logger.hpp"
#include <stdexcept>

JointLogger::JointLogger(const std::string &file_name)
    : file(file_name) {

    if (!file.is_open()) {
        throw std::runtime_error("Cannot open log file");
    }

    file << "position,velocity,target\n";
}

void JointLogger::log(const Joint &joint) {
    file << joint.getPosition() << "," << joint.getVelocity() << "," << joint.getTarget() << "\n";
}