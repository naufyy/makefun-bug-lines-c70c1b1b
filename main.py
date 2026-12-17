import os

ENTRY = (
    "Password manager locked me out after I changed "
    "the master password to a grocery list I later ate"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
