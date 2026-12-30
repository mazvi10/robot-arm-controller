# Author: Mazvita Nhidza
# Title: socket_bridge.py
# Purpose: Creates the socket server for TCP communication

import socket, math

HOST = "127.0.0.1" # local host
PORT = 5000
DT = 1 / 60
MAX_EFFORT = 20.0

def start_server(arm_art, indices, simulation_manager):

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

                    # message handling
                    reply = handle_command(message, arm_art, indices, simulation_manager)

                    # Respond to client
                    conn.sendall(reply.encode("utf-8"))

                    print(f"Sent: {reply.strip()}", flush=True)

def read_state(arm_art, indices):

    shoulder, elbow = indices

    positions = arm_art.get_dof_positions().numpy()
    velocities = arm_art.get_dof_velocities().numpy()

    return (
        float(positions[0, shoulder]),
        float(positions[0, elbow]),
        float(velocities[0, shoulder]),
        float(velocities[0, elbow])
    )

def format_state(state):

    a1, a2, v1, v2 = state

    return (
        f"STATE {a1:.8f} {a2:.8f} "
        f"{v1:.8f} {v2:.8f}\n"
    )

def handle_command(message, arm_art, indices, simulation_manager):

    parts = message.split()

    # Read current measurements
    if parts == ["GET"]:
        return format_state(read_state(arm_art, indices))

    # Apply torque commands
    if len(parts) == 3 and parts[0] == "EFFORT":

        try:
            shoulder_effort = float(parts[1])
            elbow_effort = float(parts[2])

            if not math.isfinite(shoulder_effort) or not math.isfinite(elbow_effort):
                raise ValueError("Non-finite effort")

        except ValueError:
            return "ERROR Invalid effort\n"

        # Check effort limits
        if abs(shoulder_effort) > MAX_EFFORT or abs(elbow_effort) > MAX_EFFORT:
            return "ERROR Effort limit exceeded\n"

        # Apply torque
        arm_art.set_dof_efforts(
            [shoulder_effort, elbow_effort],
            dof_indices=indices
        )

        # Advance physics
        simulation_manager.step(steps=1)

        return format_state(read_state(arm_art, indices))

    return "ERROR Invalid command\n"

def main():

    from arm_model import (simulation_app,init_stage,create_arm, Articulation,SimulationManager)

    try:
        stage = init_stage()
        arm_path = create_arm(stage)
        arm_art = Articulation(arm_path)

        SimulationManager.setup_simulation(DT, "cpu")
        SimulationManager.initialize_physics()

        try:
            assert arm_art.num_dofs == 2

            shoulder = arm_art.dof_names.index("Shoulder")
            elbow = arm_art.dof_names.index("Elbow")

            indices = [shoulder, elbow]

            arm_art.set_dof_positions([0.0, 0.0], dof_indices=indices)

            arm_art.set_dof_velocities([0.0, 0.0], dof_indices=indices)

            print("Simulation initialized", flush=True)

            start_server(arm_art, indices, SimulationManager)

        finally:
            SimulationManager.invalidate_physics()

    finally:
        simulation_app.close()

if __name__ == "__main__":
    main()