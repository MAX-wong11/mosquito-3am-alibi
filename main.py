import os

ENTRY = (
    "3:04 a.m., behind your bedside bookshelf: I bit your left ankle. "
    "Five stars. Would dine again."
)


def main():
    assert 1 <= len(ENTRY) <= 100, len(ENTRY)
    assert "\n" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        print(ENTRY)


if __name__ == "__main__":
    main()
