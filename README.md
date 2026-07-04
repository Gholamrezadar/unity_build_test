# Unity Build System Practice

Wanted to compare unity build system with a normal C++ system.

I generated 500 simple C++ classes using a python script.

This branch includes very large header files in each header file.

```bash
python generate.py 500
```

class1.cpp as an example:

```cpp
#include "Class1.h"
#include <string>
#include <vector>
#include <map>
#include <random>
#include <iostream>
#include <memory>
#include <functional>

Class1::Class1() {}

std::string Class1::name() const {
    return "Class1";
}

```

ChatGPT's attempt at explaining the difference:

```scala
Normal Build
├── "main.cpp"
├── "foo.cpp"
└── "bar.cpp"
→ Each .cpp compiled separately → linked together

Unity Build
└── unity_build.cpp
    ├── #include "main.cpp"
    ├── #include "foo.cpp"
    └── #include "bar.cpp"
→ Only unity_build.cpp is compiled so only one translation unit (no linking required)
```

## Comparison

| Method | Build Time |
| ------ | ---------- |
| Normal | 14700 ms   |
| Unity  | 750 ms     |

The linking process seems to be a huge bottleneck here. I need to test this system in an actual project to confirm the difference (note to self).
Also in the normal version, each header file is compiled once for each translation unit.

## Unity Version

The Unity version has a CMakeLists.txt file like this:

```CMake
project(unity_project LANGUAGES CXX)

include_directories(include)
add_executable(unity_project src/unity_build.cpp)
```

every `.cpp` file is included in the `unity_build.cpp` file and only this file is built (single object file)

## Normal Version

In the normal version, every single file is added to be built as a seperate object file and only the headers are included in the main.cpp file.

```CMake
project(normal_project LANGUAGES CXX)

include_directories(include)
file(GLOB SOURCES src/*.cpp)
add_executable(normal_project ${SOURCES})
```

## Credit

Gholamreza Dar 2025
