"""Morse Code Cough: one-line entry for make.fun.

The program writes exactly one line - the funniest one-line excuse for calling in sick to work - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 118 UTF-8 characters, inside the 1-160 gate.
"""
import os

LINE = "Sorry, I can't come in - my goldfish has started coughing in Morse code, and it just spelled out 'stay home and rest.'"

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
