# Your Bus Drove Right Past Your Stop - One-Sentence Excuse
# Title: Seeing Other Vehicles
import os

ENTRY = "I saw you waving at 8:05, Priya, but after you left me for that silver taxi in yesterday's rain, I assumed we were seeing other vehicles."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
