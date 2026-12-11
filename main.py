"""Write one original one-line excuse for being late."""

ENTRY = (
    "Sorry, my toddler hid my keys in his toy oven and would not "
    "release them until I paid three grapes and apologized."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
