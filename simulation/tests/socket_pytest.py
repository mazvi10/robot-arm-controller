# Author: Mazvita Nhidza
# Title: socket_pytest.py
# Purpose: Testing the TCP client-server communication

import pytest, socket, subprocess, sys
from pathlib import Path

SERVER = Path(__file__).resolve().parents[1] / "socket_bridge.py"


@pytest.fixture
def client():

    # Start server
    server = subprocess.Popen([sys.executable, str(SERVER)], stdout=subprocess.PIPE,universal_newlines=True)

    try:
        assert "Server listening" in server.stdout.readline()

        # Connect client
        with socket.create_connection(("127.0.0.1", 5000), timeout=5) as conn:
            yield conn

    finally:
        server.terminate()
        server.wait()


@pytest.mark.parametrize("command, expected", [
    ("SET 0.3 -0.5", "STATE 0.3000 -0.5000 0.0000 0.0000"),
    ("SET 0.8 0.2", "STATE 0.8000 0.2000 0.0000 0.0000"),
    ("SET abc 0.5", "ERROR Invalid target"),
    ("SET nan 0.5", "ERROR Invalid target"),
    ("SET inf 0.5", "ERROR Invalid target"),
    ("SET 0.3", "ERROR Invalid command"),
    ("HELLO", "ERROR Invalid command"),
])

def test_commands(client, command, expected):
    client.sendall((command + "\n").encode())

    with client.makefile("r") as stream:
        reply = stream.readline().strip()

    assert reply == expected