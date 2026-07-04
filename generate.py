import os
import sys
from pathlib import Path

def generate_project(base_dir: Path, project_name: str, num_files: int, unity: bool):
    """
    Generate a C++ project with either normal or unity build system.
    """
    # Project root
    project_dir = base_dir / project_name
    include_dir = project_dir / "include"
    src_dir = project_dir / "src"

    include_dir.mkdir(parents=True, exist_ok=True)
    src_dir.mkdir(parents=True, exist_ok=True)

    # Generate header + source files
    for i in range(1, num_files + 1):
        header_path = include_dir / f"Class{i}.h"
        source_path = src_dir / f"Class{i}.cpp"

        # Header file
        header_code = f"""#pragma once
#include <string>
#include <vector>
#include <map>
#include <random>
#include <iostream>
#include <memory>
#include <functional>

class Class{i} {{
public:
    Class{i}();
    std::string name() const;
}};
"""
        header_path.write_text(header_code)

        # Source file
        source_code = f"""#include "Class{i}.h"

Class{i}::Class{i}() {{}}

std::string Class{i}::name() const {{
    return "Class{i}";
}}
"""
        source_path.write_text(source_code)

    # Generate main.cpp
    main_code = "#include <iostream>\n"
    for i in range(1, num_files + 1):
        main_code += f'#include "Class{i}.h"\n'
    main_code += "\nint main() {\n"
    for i in range(1, num_files + 1):
        main_code += f"    Class{i} obj{i};\n"
        main_code += f"    std::cout << obj{i}.name() << \"\\n\";\n"
    main_code += "    return 0;\n}\n"
    (src_dir / "main.cpp").write_text(main_code)

    # Unity build file (only if unity == True)
    if unity:
        unity_code = ""
        for i in range(1, num_files + 1):
            unity_code += f'#include "Class{i}.cpp"\n'
        unity_code += '#include "main.cpp"\n'
        (src_dir / "unity_build.cpp").write_text(unity_code)

    # CMakeLists.txt
    cmake_code = f"""cmake_minimum_required(VERSION 3.10)
project({project_name} LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

include_directories(include)

"""
    if unity:
        cmake_code += f"add_executable({project_name} src/unity_build.cpp)\n"
    else:
        cmake_code += f"file(GLOB SOURCES src/*.cpp)\n"
        cmake_code += f"add_executable({project_name} ${{SOURCES}})\n"

    (project_dir / "CMakeLists.txt").write_text(cmake_code)

    print(f"✅ Generated project: {project_dir}")


if __name__ == "__main__":
    # Usage: python generate_projects.py <num_files>
    num_files = int(sys.argv[1]) if len(sys.argv) > 1 else 5

    base_dir = Path("generated_projects")
    base_dir.mkdir(exist_ok=True)

    generate_project(base_dir, "normal_project", num_files, unity=False)
    generate_project(base_dir, "unity_project", num_files, unity=True)

