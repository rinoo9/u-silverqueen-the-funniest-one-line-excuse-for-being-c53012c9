import os

EXCUSE = (
    "Sorry I'm late \u2014 I put my phone on charge, "
    "myself on snooze, and only one of us reached 100%."
)


def main():
    # The phone made it to full; its owner is the punchline.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
