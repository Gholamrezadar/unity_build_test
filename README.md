# Unity Build System Practice

Wanted to compare unity build system with a normal C++ system.

I generated 500 simple C++ classes using a python script.

This branch includes very large header files in each header file.

```bash
python generate.py 500
```

class1.cpp as an example: (note the added heavy includes)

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

## Comparison

| Method (Heavy includes)    | Build Time |
| -------------------------- | ---------- |
| Normal                     | 14700 ms   |
| Unity                      | 750 ms     |
| Normal + CMake Unity Build | 2000 ms    |

| Method (Only `<string>`) | Build Time |
| ------------------------ | ---------- |
| Normal                   | 5500 ms    |
| Unity                    | 600 ms     |

Adding

```CMake
set_target_properties(normal_project PROPERTIES UNITY_BUILD ON)
```

to the normal version CMakeLists.txt file, reduces the build time to 2000 ms.

The linking process seems to be a huge bottleneck here. I need to test this system in an actual project to confirm the difference (note to self).
Also in the normal version, each header file is compiled once for each translation unit.

## Projects

### Unity Version

The Unity version has a CMakeLists.txt file like this:

```CMake
project(unity_project LANGUAGES CXX)

include_directories(include)
add_executable(unity_project src/unity_build.cpp)
```

every `.cpp` file is included in the `unity_build.cpp` file and only this file is built (single object file)

### Normal Version

In the normal version, every single file is added to be built as a seperate object file and only the headers are included in the main.cpp file.

```CMake
project(normal_project LANGUAGES CXX)

include_directories(include)
file(GLOB SOURCES src/*.cpp)
add_executable(normal_project ${SOURCES})
```

## Credit

- Gholamreza Dar 2025
