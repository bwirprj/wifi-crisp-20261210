import os

LINE = (
    "Our Wi-Fi password is literally password. "
    "We set it in 2019 and just stopped caring years ago."
)


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 120:
        raise ValueError("the punchline must stay within 120 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
