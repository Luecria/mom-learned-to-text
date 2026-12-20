# Entry polished after a first run.
# Entry polished after a first run.
"""Generate the make.fun bounty entry."""

ENTRY = "HI SWEETIE THIS IS MOM!!! I AM NOT YELLING, THE LETTERS ARE JUST BIGGER. DEREK STOP REPLYING ALL, I MEANT YOUR BROTHER."

import os

assert len(ENTRY) <= 120


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")

    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")

    print(ENTRY)


if __name__ == "__main__":
    main()
