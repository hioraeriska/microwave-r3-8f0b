import os

ENTRY = (
    "Please cover your fish, dear colleagues: Tuesday's salmon joined "
    "the 10:00 client call, and the client now requests it by name."
)
# Gate: entry.txt must be 1-160 characters, one line.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
