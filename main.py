import os

ENTRY = (
    "Fourth cold meatball at 2:47, still whispering 'one won't show'"
    "\u2014you'll blame your husband, who counted all 17 for his father's visit."
)


def check_entry(text):
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert "\n" not in text, "entry must be one line"
    assert "still whispering" in text, "running verb missing"
    return text


def check_scene(text):
    for token in ("meatball", "2:47", "17", "husband"):
        assert token in text, token
    return text


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def main():
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(check_scene(check_entry(ENTRY)) + "\n")


if __name__ == "__main__":
    main()
