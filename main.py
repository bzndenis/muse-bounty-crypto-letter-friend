import os

TEXT = "Hey. I know that hollow feeling - I had it too, the first time I watched a coin I believed in drop by half overnight. I had put in money I needed, because everyone online sounded so sure, and then I checked the price twenty times a day while it fell. The one lesson I kept is this: only ever risk money you could lose without losing sleep: the moment a trade is bigger than a night's sleep, it owns you. You are not stupid for trusting something new; you are just early in learning how it works. Take a week away from the charts, write down exactly what happened, and come back smaller and slower. The market will still be there. So will I."


def main():
    assert 1 <= len(TEXT) <= 700, f"entry is {len(TEXT)} chars, limit is 1-700"
    assert TEXT.strip() == TEXT and "\n" not in TEXT, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
