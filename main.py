#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument entry. Prints the line and writes /output/entry.txt."""
import os
LINE = "New rule: your next message must compliment the person you're arguing with—specific, sincere, and impossible to screenshot against you."
def main() -> None:
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
if __name__ == "__main__":
    main()
