import os

ENTRY = (
    "Morning! I told the coffee maker you cheated on it with energy "
    "drinks, so now it wants an apology before coffee."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(output_path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
