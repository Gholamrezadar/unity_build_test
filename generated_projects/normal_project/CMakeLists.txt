cmake_minimum_required(VERSION 3.10)
project(normal_project LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

include_directories(include)

file(GLOB SOURCES src/*.cpp)
add_executable(normal_project ${SOURCES})
# set_target_properties(normal_project PROPERTIES UNITY_BUILD ON)
