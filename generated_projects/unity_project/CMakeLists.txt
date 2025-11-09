cmake_minimum_required(VERSION 3.10)
project(unity_project LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

include_directories(include)

add_executable(unity_project src/unity_build.cpp)
