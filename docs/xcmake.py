# xcmake.py
# ---------
# A lightweight, python3 script for macOS C++ developers that adds syntax highlighting to CMake files (CMakeLists.txt and *.cmake) inside Xcode projects.
# 
# Copyright (c) 2026 Gammasoft. All rights reserved.
# 
# Usage: python3 xcmake.py [<project-path>/]<project-name>[.xcodeproj[/project.pbxproj]]

import re
import sys

if len(sys.argv) < 2:
  sys.exit(1)

pbxproj_path = sys.argv[1].rstrip('/')

if pbxproj_path.endswith('.xcodeproj'):
  pbxproj_path = os.path.join(pbxproj_path, 'project.pbxproj')
elif not pbxproj_path.endswith('.pbxproj'):
  pbxproj_path += '.xcodeproj/project.pbxproj'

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
