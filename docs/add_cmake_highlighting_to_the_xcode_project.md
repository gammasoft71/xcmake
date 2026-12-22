# Add CMake highlighting to the Xcode project

Add CMake syntax highlighting to the Xcode project

using xcmake.py :

```py
import re
import sys

if len(sys.argv) < 2:
    sys.exit(1)

pbxproj_path = sys.argv[1]

with open(pbxproj_path, 'r', encoding='utf-8') as f:
    content = f.read()

def replace_file_type(match):
    line = match.group(0)
    if 'lastKnownFileType' in line or 'explicitFileType' in line:
        return re.sub(r'(?:lastKnownFileType|explicitFileType)\s*=\s*[^;]+;', 'explicitFileType = sourcecode.make;', line)
    return line

new_content = re.sub(r'[^\n]*isa = PBXFileReference;[^\n]*(?:CMakeLists\.txt|\.cmake)[^\n]*', replace_file_type, content)

with open(pbxproj_path, 'w', encoding='utf-8') as f:
    f.write(new_content)
```

## Add to CMakeFileLists.txt solution file:

```cmake
if (CMAKE_GENERATOR STREQUAL "Xcode")
  add_custom_target(AddXcodeCmakeSyntax ALL COMMAND python3 "${CMAKE_CURRENT_SOURCE_DIR}/xcmake.py" "${CMAKE_BINARY_DIR}/${PROJECT_NAME}.xcodeproj/project.pbxproj" COMMENT "Applying Makefile coloring to CMake files in Xcode")
endif ()
```

## Add to CMakeFileLists.txt project file:

```cmake
if (CMAKE_GENERATOR STREQUAL "Xcode")
    add_dependencies(${PROJECT_NAME} AddXcodeCmakeSyntax)
endif ()
```
