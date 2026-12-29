# Author: Mazvita Nhidza
# Title: socket_bridge.py
# Purpose: Creates the socket server for TCP communication

import socket, math

HOST = "127.0.0.1" # local host
PORT = 5000


def start_server():

    #TCP socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server: #IPV4, TCP
        
        server.setsockopt( socket.SOL_SOCKET, socket.SO_REUSEADDR,1)#port reusability after restarting
        server.bind((HOST, PORT))

        # Listening for connections
        server.listen(1)
        print(f"Server listening on {HOST}:{PORT}", flush=True)

        # Accepting a client
        conn, addr = server.accept()

        with conn:
            print(f"Connected to {addr}", flush=True)
            buffer = b""
            while True:

                # Receive incoming bytes
                data = conn.recv(1024)

                if not data: #disconnection
                    print("Client disconnected")
                    break
                buffer += data

                # byte to message handling
                while b"\n" in buffer:

                    line, buffer = buffer.split(b"\n", 1)
                    message = line.decode("utf-8")
                    print(f"Received: {message}", flush=True)
                    parts = message.split()


                    if len(parts) == 3 and parts[0] == "SET":
                        try:
                            #link targets
                            shoulder = float(parts[1])
                            elbow = float(parts[2])

                            if not math.isfinite(shoulder) or not math.isfinite(elbow):
                                raise ValueError("Non-finite target")

                            # Mock joint measurements
                            shoulder_velocity = 0.0
                            elbow_velocity = 0.0

                            reply= (
                                f"STATE {shoulder:.4f} "
                                f"{elbow:.4f} "
                                f"{shoulder_velocity:.4f} "
                                f"{elbow_velocity:.4f}\n"
                            )
                        except ValueError:
                            reply= "ERROR Invalid target\n"
                    else:
                        reply= "ERROR Invalid command\n"


                    # Respond to client
                    conn.sendall(reply.encode("utf-8"))

                    print(f"Sent: {reply.strip()}", flush=True)


if __name__ == "__main__":
    start_server()