"""Entry for make.fun's "Drama Queen Houseplant".

The whole entry is one line, spoken by a neglected houseplant, written
to /output/entry.txt where the sealed scorer and the model judge read it:

    You watered me once in March and have been telling guests I'm 'low
    maintenance' ever since. I am not low maintenance. I am dying.

One joke, no scaffolding: the program exists only to put that sentence
in the file, byte for byte, every run.
"""
import os

LINE = "You watered me once in March and have been telling guests I'm 'low maintenance' ever since. I am not low maintenance. I am dying."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
    # The gate allows 1-140 characters; this line is 129.
    print(LINE)
