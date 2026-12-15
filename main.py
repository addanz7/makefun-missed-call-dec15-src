import os

ENTRY = "I saw it ring, reached for it, and knocked my coffee straight onto my laptop instead."

assert len(ENTRY) <= 120, len(ENTRY)
assert "\n" not in ENTRY

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
