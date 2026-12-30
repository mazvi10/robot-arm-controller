#include "sim_hal.hpp"
#include <sstream>
#include <stdexcept>
#include <iomanip>
#include <cmath>

SimHAL::SimHAL(const std::string& host, int port)
    : client(host, port)
{
    if (client.connect() != 0) {
        throw std::runtime_error( "Failed to connect to simulation" );
    }
}

JointState SimHAL::parseState(const std::string& response){
    std::istringstream stream(response);
    std::string command;
    JointState state;

    if (!(stream >> command >> state.position[0] >> state.position[1]
            >> state.velocity[0] >> state.velocity[1])|| command != "STATE") {

        throw std::runtime_error( "Invalid state response: " + response);
    }

    std::string extra;

    if (stream >> extra) {
        throw std::runtime_error( "Unexpected data in state response" );
    }

    for (int i = 0; i < 2; i++) {
        if (!std::isfinite(state.position[i]) ||
            !std::isfinite(state.velocity[i])) {

            throw std::runtime_error(
                "Non-finite joint measurement"
            );
        }
    }

    return state;
}

JointState SimHAL::readState()
{
    if (client.send_msg("GET\n") <= 0) {
        throw std::runtime_error("Failed to request state");
    }

    std::string response;

    if (client.receive_msg(response) <= 0) {
        throw std::runtime_error("Failed to receive state");
    }

    return parseState(response);
}

void SimHAL::applyEffort(const std::array<double, 2>& effort){

    if (!std::isfinite(effort[0]) || !std::isfinite(effort[1])) {
        throw std::runtime_error("Invalid effort");
    }

    std::ostringstream message;
    message << std::setprecision(17)<< "EFFORT "<< effort[0] << " "<< effort[1] << "\n";

    if (client.send_msg(message.str()) <= 0) {
        throw std::runtime_error("Failed to send effort");
    }

    std::string response;
    if (client.receive_msg(response) <= 0) {
         throw std::runtime_error("Failed to receive updated state");
    }

    parseState(response);
}