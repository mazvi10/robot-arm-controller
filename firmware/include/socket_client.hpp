#pragma once

#include <string>

class SocketClient {
private:
    // Private member variables
    int port;
    int sock_fd;
    std::string host;


public:
    // Constructor
    SocketClient(const std::string& host, int port);

    // Destructor
    ~SocketClient();

    // Connection functions
    int connect();
    void disconnect();
    bool is_connected() const;

    // Communication functions
    int receive_msg(std::string& msg);
    int send_msg(const std::string& msg);
};