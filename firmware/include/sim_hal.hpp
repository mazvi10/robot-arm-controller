#pragma once

#include "hal.hpp"
#include "socket_client.hpp"

class SimHAL: public HAL {

private:
    SocketClient client;
    JointState parseState(const std::string& response);

public:
    SimHAL(const std::string& host, int port);

    JointState readState() override;

    void applyEffort(const std::array<double, 2> &effort) override;
};