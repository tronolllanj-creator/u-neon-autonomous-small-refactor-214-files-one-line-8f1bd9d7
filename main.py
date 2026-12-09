"""Write a specific text line to the designated output directory entry.txt file."""

import os

LINE = "Small CSS tweak, diff stat: plus 14880, minus 13522, files changed: 214, have a great weekend."
# Entry validated: output is 1-140 chars, one line, deterministic.

def main():
    content = LINE + "\n"
    if not (1 <= len(content) <= 140 and content.strip()):
        raise ValueError("Invalid content length or format")
    
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(out_path)
    print(len(content))

if __name__ == "__main__":
    main()
