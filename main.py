import os

LINE = (
    "At midnight I opened the fridge for one grape and was immediately "
    "promoted to CEO of a failing restaurant whose only staff, customer, "
    "and health inspector were all me in socks."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
