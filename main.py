"""One line from the mosquito that found you at 3 a.m."""

import os

ENTRY = "3:14 a.m. Your fan flew me to your pillow, bit your right ear 9 times, rode back for the left ear."
CAP = 100


def main() -> None:
    data = ENTRY.encode("ascii")
    assert len(data) <= CAP, f"entry is {len(data)} bytes, cap is {CAP}"
    assert ENTRY.isascii()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii") as f:
        f.write(ENTRY)
    print(f"{len(data)} bytes")


if __name__ == "__main__":
    main()
