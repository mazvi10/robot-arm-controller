#pragma once

#include <fstream>
#include <string>
#include "joint.hpp"

class JointLogger {
private:
    std::ofstream file;

public:
    explicit JointLogger(const std::string &file_name);

    void log(const Joint &joint);
};