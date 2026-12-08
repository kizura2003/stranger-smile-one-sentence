"""One sentence that makes a stranger smile."""

import os

LINE = (
    "Somewhere out there a dog is dreaming about you specifically, and in "
    "the dream you have unlimited bacon, warm socks, and absolutely "
    "nowhere else you need to be — and honestly, you are its favourite person."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
