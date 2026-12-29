#include "socket_client.hpp"
#include <unistd.h>
#include <sys/socket.h>
#include <arpa/inet.h>
#include <cerrno>
#include <climits>

SocketClient::SocketClient(const std::string& host, int port)
    : port(port),
     sock_fd(-1), 
     host(host){}

SocketClient::~SocketClient(){
    disconnect();
}

void SocketClient::disconnect(){
    if (sock_fd != -1) {
        close(sock_fd);
        sock_fd = -1;
    }
}

bool SocketClient::is_connected() const {
    return sock_fd != -1;
}

int SocketClient::connect(){
    //already connected
    if (is_connected()) {
        return 0;
    }

    // invalid TCP port
    if (port < 1 || port > 65535) {
        return -1;
    }

    // Create TCP socket
    sock_fd = socket(AF_INET, SOCK_STREAM, 0); //0 is TCP
    if (sock_fd == -1) {
        return -1;
    }

    // Configure server address
    sockaddr_in server_addr{};
    server_addr.sin_family = AF_INET;
    server_addr.sin_port = htons(port);

    if (inet_pton(AF_INET, host.c_str(), &server_addr.sin_addr) != 1) {
        disconnect();
        return -1;
    }

    // Establish connection
    if (::connect(sock_fd, reinterpret_cast<sockaddr*>(&server_addr), sizeof(server_addr)) == -1) {
        disconnect();
        return -1;
    }

    return 0;
}

int SocketClient::send_msg(const std::string& msg)
{
    if (!is_connected() || msg.size() > INT_MAX) {
        return -1;
    }

    size_t total_sent = 0;

    while (total_sent < msg.size()) {
        ssize_t bytes_sent = send(
            sock_fd,
            msg.c_str() + total_sent,
            msg.size() - total_sent,
            MSG_NOSIGNAL
        );

        if (bytes_sent < 0 && errno == EINTR) {
            continue;
        }

        if (bytes_sent <= 0) {
            disconnect();
            return -1;
        }

        total_sent += bytes_sent;
    }

    return static_cast<int>(total_sent);
}


int SocketClient::receive_msg(std::string& msg)
{
    msg.clear();

    // no connectection
    if (!is_connected()) {
        return -1;
    }

    char byte;
    while (true) {
        ssize_t bytes_received = recv(sock_fd, &byte, 1, 0);
        if (bytes_received < 0 && errno == EINTR) {
            continue;
        }

        if (bytes_received <= 0) {
            disconnect();
            return msg.empty() ? bytes_received : -1;
        }

        if (byte == '\n') {
            return static_cast<int>(msg.size()) + 1;
        }

        msg += byte;

        if (msg.size() >= 4096) {
            disconnect();
            return -1;
        }
    }
}