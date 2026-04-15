#!/usr/bin/env python3
"""
Tree - Directory tree viewer
Display directory structure as a tree
"""
import os
import sys

def tree(directory, prefix="", max_depth=3, depth=0):
    if depth >= max_depth:
        return
    
    try:
        entries = sorted(os.listdir(directory))
    except PermissionError:
        return
    
    for i, entry in enumerate(entries):
        if entry.startswith('.'):
            continue
        
        path = os.path.join(directory, entry)
        is_last = i == len(entries) - 1
        current_prefix = "└── " if is_last else "├── "
        is_dir = os.path.isdir(path)
        extra = "/" if is_dir else ""
        print(f"{prefix}{current_prefix}{entry}{extra}")
        
        if is_dir:
            extension = "    " if is_last else "│   "
            tree(path, prefix + extension, max_depth, depth + 1)

if __name__ == "__main__":
    directory = sys.argv[1] if len(sys.argv) > 1 else "."
    max_depth = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    
    print(".")
    tree(directory, "", max_depth)
