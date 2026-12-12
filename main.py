"""Write one loading screen tip for surviving everyday adult life."""

import os

TIP = (
    "Tip: Your laundry chair isn't storage; it's a progress bar "
    "that resets whenever you need to sit down."
)


def main() -> None:
    assert len(TIP.split()) <= 25, "tip must stay within 25 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TIP + "\n")
    print(TIP)


if __name__ == "__main__":
    main()
