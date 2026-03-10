#!/usr/bin/env python3
import shutil
import sys

OUTPUT_FILE = "lab1zd1.txt"

def main() -> int:
    if len(sys.argv) < 2:
        print("No file provided")
        return -1
    
    try:
        shutil.copy(sys.argv[1], OUTPUT_FILE)
    except OSError as e:
        print(f"Unable to copy a file\n{e}")
        return -2
    
    return 0

if __name__ == "__main__":
    sys.exit(main())