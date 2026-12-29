#include <iostream>
#include "socket_client.hpp"

int main()
{
    SocketClient client("127.0.0.1", 5000);

    if (client.connect() == -1) {
        std::cerr << "Connection failed\n";
        return 1;
    }

    std::cout << "Connected to Python server\n";

    if (client.send_msg("SET 0.3 -0.5\n") == -1) {
        std::cerr << "Sending failed\n";
        return 1;
    }

    std::string response;
    if (client.receive_msg(response) <= 0) {
        std::cerr << "Receiving failed\n";
        return 1;
    }

    std::cout << "Server response: " << response << '\n';

    client.disconnect();

    std::cout << "Disconnected\n";

    return 0;
}