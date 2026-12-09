# xcmake

A lightweight, self-contained CLI utility for macOS C++ developers that adds syntax highlighting to CMake files (`CMakeLists.txt` and `*.cmake`) inside Xcode projects.

## Why?

By default, Xcode does not natively support CMake syntax highlighting and treats `CMakeLists.txt` and `.cmake` files as plain text. Furthermore, every time CMake reconfigures a project (`cmake -G Xcode`), any manual file-type adjustments inside `.xcodeproj` are overwritten.

`xcmake` solves this by automatically patching the `project.pbxproj` file to set CMake file references to `sourcecode.make`, giving you clean, readable syntax highlighting (comments, variables, strings) in Xcode without needing third-party plugins.

## Features

- **Zero dependencies**: Self-contained Bash script with an embedded Python helper (automatically extracted to a temporary file and cleaned up on exit).
- **Auto-detection**: Automatically detects the `.xcodeproj` bundle if only one exists in the build directory.
- **Custom build directories**: Supports custom output folders via `-b` / `--build-dir`.
- **CI / Script friendly**: Includes a `-q` / `--quiet` mode for seamless integration into build scripts.

## Requirements

- macOS
- Bash
- Python 3 (pre-installed with Xcode Command Line Tools)

## Installation

### Via Homebrew (Recommended)

```bash
brew install gammasoft71/tap/xcmake
```

To upgrade to a newer version later:

```bash
brew update && brew upgrade xcmake
```

### Manual Installation

1. Download the `xcmake` script from the [latest release](https://github.com) or clone this repository:
   ```bash
   git clone https://github.com
   cd xcmake
   ```

2. Make the script executable and move it to a directory in your `PATH` (e.g., `/usr/local/bin` or `~/bin`):
   ```bash
   chmod +x xcmake
   mv xcmake /usr/local/bin/
   ```

## Usage

```text
xcmake [OPTIONS] [<project_name>]
```

### Options

| Option | Description |
| :--- | :--- |
| `-b, --build-dir <dir>` | Specify a custom build directory (default: `./build`) |
| `-q, --quiet` | Suppress standard output messages (errors are still printed to `stderr`) |
| `-h, --help` | Show help message and exit |
| `-v, --version` | Show script version and exit |

### Examples

**1. Standard workflow (auto-detect project in `./build`)**
```bash
cmake -G Xcode -B build
xcmake
```

**2. Specify a project name explicitly**
```bash
xcmake MyProject
```

**3. Use a custom build directory**
```bash
cmake -G Xcode -B out/xcode
xcmake -b out/xcode
```

**4. Quiet mode (for automated scripts or Makefiles)**
```bash
cmake -G Xcode -B build && xcmake -q
```

## How It Works

1. Locates the target `project.pbxproj` file inside `<build_dir>/<project_name>.xcodeproj`.
2. Creates a secure temporary Python script using `mktemp` and registers a `trap` to guarantee cleanup upon exit.
3. Updates `PBXFileReference` entries matching `CMakeLists.txt` or `.cmake` to use `explicitFileType = sourcecode.make;`.

## License

Copyright (c) 2026 Gammasoft.  
Released under the MIT License. See [LICENSE](LICENSE.md) for details.
