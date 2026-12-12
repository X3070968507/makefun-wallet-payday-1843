import os


ENTRY_LINE = (
    "Yesterday I was a savings account; today I'm $4.62, a "
    "hawker-centre kopi receipt, and the $180 I swore was 'just a "
    "top-up' for my cousin's wedding angbao."
)


def main():
    line = ENTRY_LINE
    assert len(line) <= 200, len(line)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
