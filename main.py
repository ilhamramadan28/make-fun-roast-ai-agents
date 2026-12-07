import os

ROAST = "Ten agents held a three-hour stand-up, burned $47 in tokens, and voted unanimously that the human should do the work."


def main():
    # Gate is 1-160 chars, single sentence; the roast is 117 chars.
    assert 1 <= len(ROAST) <= 160, len(ROAST)
    assert ROAST.count(".") == 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
