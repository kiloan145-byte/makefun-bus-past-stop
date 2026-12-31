# Your Bus Drove Right Past Your Stop - One-Sentence Excuse
# Title: One More Stop of Dignity
# Final rebuild: the bus protects Priya from her mother's public verdict.
import os

ENTRY = "I passed you at 8:05, Priya, because your mother boarded at 8:04, took your seat, and told all 31 passengers why you're still single; I was buying you one more stop of dignity."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
