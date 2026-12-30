cmake_minimum_required(VERSION 3.16)

project(RobotArmController LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Controller library

add_library(robot_controller STATIC
    src/joint.cpp
    src/joint_logger.cpp
    src/socket_client.cpp
    src/mock_hal.cpp
    src/pid.cpp
    src/sim_hal.cpp)

target_include_directories(robot_controller PUBLIC
    include)

target_compile_options(robot_controller PRIVATE -Wall -Wextra)


# DEMO EXECUTABLE 

add_executable(joint_demo src/main.cpp)

target_link_libraries(joint_demo PRIVATE
    robot_controller)



# TESTING 
enable_testing()

add_executable(test_joint tests/test_joint.cpp)

target_link_libraries(test_joint PRIVATE robot_controller)

add_test(NAME JointSmokeTest COMMAND test_joint)

# socket testing

#add_executable(socket_test src/socket_test.cpp)

#target_link_libraries(socket_test PRIVATE
#   robot_controller)

#add_test(NAME SOCKTest COMMAND socket_test)


# mock_hal testing
add_executable(test_hal tests/test_hal.cpp)

target_link_libraries(test_hal PRIVATE robot_controller)

add_test(NAME HALTest COMMAND test_hal)

# pid testing
add_executable(test_pid tests/test_pid.cpp)

target_link_libraries(test_pid PRIVATE robot_controller)

add_test(NAME PIDTest COMMAND test_pid)

# integration testing for control

add_executable(control_demo src/control_demo.cpp)

target_link_libraries(control_demo PRIVATE robot_controller)

# Simulation HAL integration testing

add_executable(test_sim_hal src/test_sim_hal.cpp)

target_link_libraries(test_sim_hal PRIVATE
    robot_controller)

# Closed-loop simulation testing

add_executable(test_closed_loop tests/test_closed_loop.cpp)

target_link_libraries(test_closed_loop PRIVATE
    robot_controller)