#!/usr/bin/env python3
"""Writes a warm, dry-witted, specific-voiced out-of-office one-liner to /output/entry.txt."""
import os

def main():
    output_dir = "/output"
    output_file = os.path.join(output_dir, "entry.txt")
    
    os.makedirs(output_dir, exist_ok=True)
    
    line = "Out until Monday, currently losing a staring contest with my sourdough starter. For fires, ask Dave."
    
    # Runtime guard assertions
    assert isinstance(line, str), "Line must be a string"
    assert 1 <= len(line) <= 120, f"Line length {len(line)} out of range 1-120"
    assert not line.isspace(), "Line cannot be only whitespace"
    assert "\n" not in line and "\r" not in line, "Line must be a single line without embedded newlines"

    content = line + "\n"
    
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(content)

if __name__ == "__main__":
    main()
