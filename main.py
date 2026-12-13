import os

ENTRY = "★★☆☆☆ Lydia here: 'I am sworn to carry your burdens' was not consent to haul 400 cheese wheels across Skyrim. Two stars—the second is in my inventory with the cheese."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
