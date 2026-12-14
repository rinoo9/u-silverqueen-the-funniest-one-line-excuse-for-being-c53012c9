import os

ENTRY = (
    "Sorry I'm late: Google Maps said 12 minutes, Mom said eat first, "
    "and the rice cooker said 18 \u2014 I obeyed the one that feeds me."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
