"""Not Seating You Two Together Again.

The bus itself is speaking to Marta at her stop. It remembers Daniel
boarding at Elm at 8:03 still wearing the ring he never gave back, and it
remembers the March 14 incident report well enough to keep the two of
them on opposite sides of its doors today.
"""

import os

SENTENCE = (
    "Sorry, Marta — at 8:03 your ex Daniel got on at Elm still wearing "
    "the ring he never gave back, and after the March 14 incident report "
    "I am not seating you two together again."
)


def write_entry(output_dir: str) -> str:
    """Write the sentence to entry.txt, the way the March 14 report
    was filed: one line, exactly as spoken, nothing added."""
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")
    return entry_path


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        write_entry(output_dir)
    print(SENTENCE)


if __name__ == "__main__":
    main()
