#!/usr/bin/env python3
import os

def main():
    output_dir = "/output"
    output_file = os.path.join(output_dir, "entry.txt")
    
    os.makedirs(output_dir, exist_ok=True)
    
    line = "Out until Monday, currently losing a staring contest with my sourdough starter. For fires, ask Dave."
    content = line + "\n"
    
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(content)

if __name__ == "__main__":
    main()
