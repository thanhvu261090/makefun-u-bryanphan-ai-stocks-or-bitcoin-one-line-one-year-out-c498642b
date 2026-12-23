import os

ENTRY = (
    "Bitcoin beats AI stocks this year: AI shares must deliver perfection "
    "to justify their price, Bitcoin only needs doubt about everything else."
)


def main():
    assert len(ENTRY) <= 180 and "\n" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
