cmake_minimum_required(VERSION 3.16)

project(RobotArmController LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Controller library

add_library(robot_controller STATIC
    src/joint.cpp
    src/joint_logger.cpp
    src/socket_client.cpp)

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

add_executable(socket_test src/socket_test.cpp)

target_link_libraries(socket_test PRIVATE
    robot_controller)