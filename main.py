#!/usr/bin/env python3
"""Write the one-line entry to output with validation."""

import os

TEXT = "Five more minutes, I swear — then I'll rise like a responsible adult, make the bed, and stop lying to both of us."

def validate(text: str) -> None:
    """Validate text is a single line of 1-160 characters."""
    if "\n" in text or "\r" in text:
        raise ValueError("Text must be a single line (no newline characters)")
    if len(text) < 1:
        raise ValueError("Text must be at least 1 character")
    if len(text) > 160:
        raise ValueError(f"Text is {len(text)} characters, must be 160 or fewer")

def main():
    validate(TEXT)
    
    # Try /output first, fall back to ./output relative to this script
    output_dir = "/output"
    if not os.access(output_dir, os.W_OK):
        output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    
    char_count = len(TEXT)
    print(f"Wrote {char_count} characters to {output_path}")

if __name__ == "__main__":
    main()
