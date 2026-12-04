# Entry program for a make.fun one-line contest.
import os

# Jupiter pumps; Mercury eats the gas.
LINE = "Jupiter pumps your bags while Mercury eats your gas: your dead memecoin moons next week, the day after you sell."


def main():
    assert len(LINE.split()) <= 20, "horoscope exceeds 20 words"
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
