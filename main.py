ENTRY = ("Identical wrapping paper + elf dyslexia: 42 Maple's gift to 24 "
         "Maple. Mrs. Claus called it a prank. GPS sent me to the wrong "
         "chimney. Ho ho ho, not my fault!")


def main() -> None:
    import os
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
